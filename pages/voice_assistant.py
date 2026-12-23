import base64
import math
import os
import re
import unicodedata

import streamlit as st
import streamlit.components.v1 as components

from utils.crop_guidance import assess_crop_suitability
from utils.database import Database
from utils.location_data import countries, districts, states, villages
from utils.ml_model import get_crop_forecast_model
from utils.recommendations import generate_recommendations
from utils.speech import synthesize_speech
from utils.translations import translate, translate_text_or_key


_voice_component = components.declare_component(
    "farmer_voice_assistant",
    path=os.path.join(os.path.dirname(__file__), "..", "utils", "voice_component"),
)

_CROP_OPTIONS = ["Rice", "Wheat", "Maize", "Millet", "Sorghum", "Pulses"]
_SPEECH_LANGUAGES = {
    'English': 'en-IN',
    'Hindi': 'hi-IN',
    'Telugu': 'te-IN',
}
_SEASON_OPTIONS = ["Kharif", "Rabi", "Summer"]
_SOIL_OPTIONS = ["Loamy", "Sandy", "Clay", "Silty"]
_IRRIGATION_OPTIONS = ["Drip", "Flood", "Sprinkler", "Rainfed"]
_NUMERIC_RANGES = {
    'farm_area': (0.1, 100.0),
    'rainfall': (400, 2000),
    'temperature': (10, 40),
    'humidity': (30, 95),
    'fertilizer_usage': (0, 200),
    'previous_yield': (0.5, 8.0),
}
_NUMERIC_STEPS = {
    'rainfall': 50,
    'temperature': 1,
    'humidity': 5,
    'fertilizer_usage': 10,
    'previous_yield': 0.5,
}


def _synthesize_or_report(text, language):
    try:
        return synthesize_speech(text, language), None
    except (OSError, RuntimeError) as error:
        return '', str(error)


def _question_steps(answers):
    return [
        ('farmer_name', 'text', None),
        ('country', 'choice', countries()),
        ('state', 'choice', states(answers['country']) if 'country' in answers else []),
        (
            'district',
            'choice',
            districts(answers['country'], answers['state'])
            if 'country' in answers and 'state' in answers else [],
        ),
        (
            'village',
            'choice',
            villages(answers['country'], answers['state'], answers['district'])
            if all(key in answers for key in ('country', 'state', 'district')) else [],
        ),
        ('crop_type', 'choice', _CROP_OPTIONS),
        ('farm_area', 'number', None),
        ('rainfall', 'number', None),
        ('temperature', 'number', None),
        ('humidity', 'number', None),
        ('season', 'choice', _SEASON_OPTIONS),
        ('soil_type', 'choice', _SOIL_OPTIONS),
        ('irrigation_type', 'choice', _IRRIGATION_OPTIONS),
        ('fertilizer_usage', 'number', None),
        ('previous_yield', 'number', None),
    ]


def _choice_label(field, value):
    prefix = {
        'crop_type': 'forecast_crop_',
        'season': 'forecast_season_',
        'soil_type': 'forecast_soil_',
        'irrigation_type': 'forecast_irrigation_',
    }.get(field)
    return translate(prefix + value.lower()) if prefix else value


_NUMBER_WORDS = {
    'English': {
        'zero': 0, 'oh': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
        'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
        'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14,
        'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18,
        'nineteen': 19, 'twenty': 20, 'thirty': 30, 'forty': 40,
        'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80,
        'ninety': 90,
    },
    'Hindi': {
        'शून्य': 0, 'एक': 1, 'दो': 2, 'तीन': 3, 'चार': 4, 'पांच': 5,
        'पाँच': 5, 'छह': 6, 'छः': 6, 'सात': 7, 'आठ': 8, 'नौ': 9,
        'दस': 10, 'ग्यारह': 11, 'बारह': 12, 'तेरह': 13, 'चौदह': 14,
        'पंद्रह': 15, 'सोलह': 16, 'सत्रह': 17, 'अठारह': 18, 'उन्नीस': 19,
        'बीस': 20, 'तीस': 30, 'चालीस': 40, 'पचास': 50, 'साठ': 60,
        'सत्तर': 70, 'अस्सी': 80, 'नब्बे': 90,
    },
    'Telugu': {
        'సున్నా': 0, 'ఒకటి': 1, 'ఒక': 1, 'రెండు': 2, 'మూడు': 3,
        'నాలుగు': 4, 'ఐదు': 5, 'అయిదు': 5, 'ఆరు': 6, 'ఏడు': 7,
        'ఎనిమిది': 8, 'తొమ్మిది': 9, 'పది': 10, 'పదకొండు': 11,
        'పన్నెండు': 12, 'పదమూడు': 13, 'పద్నాలుగు': 14, 'పదిహేను': 15,
        'పదహారు': 16, 'పదిహేడు': 17, 'పద్దెనిమిది': 18, 'పంతొమ్మిది': 19,
        'ఇరవై': 20, 'ముప్పై': 30, 'నలభై': 40, 'యాభై': 50,
        'అరవై': 60, 'డెబ్బై': 70, 'ఎనభై': 80, 'తొంభై': 90,
    },
}
_DECIMAL_WORDS = {
    'English': {'point', 'dot'},
    'Hindi': {'दशमलव'},
    'Telugu': {'పాయింట్'},
}
_HUNDRED_WORDS = {
    'English': {'hundred'},
    'Hindi': {'सौ', 'सैकड़ा'},
    'Telugu': {'వంద'},
}
_THOUSAND_WORDS = {
    'English': {'thousand'},
    'Hindi': {'हज़ार', 'हजार'},
    'Telugu': {'వేలు'},
}


def _spoken_integer(tokens, language):
    words = _NUMBER_WORDS.get(language, _NUMBER_WORDS['English'])
    total = 0
    current = 0
    found = False
    for token in tokens:
        if token in words:
            current += words[token]
            found = True
        elif token in _HUNDRED_WORDS.get(language, ()):
            current = max(current, 1) * 100
            found = True
        elif token in _THOUSAND_WORDS.get(language, ()):
            total += max(current, 1) * 1000
            current = 0
            found = True
    return (total + current) if found else None


def _unicode_words(value):
    value = unicodedata.normalize('NFC', value).casefold()
    tokens = []
    current = []
    for character in value:
        if character.isspace() or unicodedata.category(character)[0] in ('P', 'S'):
            if current:
                tokens.append(''.join(current))
                current = []
        else:
            current.append(character)
    if current:
        tokens.append(''.join(current))
    return tokens


def _spoken_number(answer, language):
    normalized_digits = ''.join(
        str(unicodedata.digit(character)) if character.isdigit() else character
        for character in answer
    )
    numeric_parts = re.findall(r'(?<!\w)[+-]?\d+(?:[.,]\d+)?', normalized_digits)
    if len(numeric_parts) == 1:
        numeric = numeric_parts[0]
        if re.fullmatch(r'[+-]?\d{1,3}(?:,\d{3})+', numeric):
            numeric = numeric.replace(',', '')
        else:
            numeric = numeric.replace(',', '.')
        return float(numeric)
    if numeric_parts:
        return None

    tokens = _unicode_words(answer)
    decimal_words = _DECIMAL_WORDS.get(language, _DECIMAL_WORDS['English'])
    decimal_positions = [index for index, token in enumerate(tokens) if token in decimal_words]
    if len(decimal_positions) == 1:
        position = decimal_positions[0]
        whole = _spoken_integer(tokens[:position], language)
        fraction_tokens = tokens[position + 1:]
        fraction = _spoken_integer(fraction_tokens, language)
        if whole is not None and fraction is not None:
            return float('{}.{}'.format(whole, fraction))
        return None
    if decimal_positions:
        return None
    return _spoken_integer(tokens, language)


def _normalized_choice_text(value):
    return ' '.join(_unicode_words(value))


def _choice_matches(answer, options, field):
    normalized_answer = _normalized_choice_text(answer)
    matches = []
    for option in options:
        for label in (option, _choice_label(field, option)):
            normalized_label = _normalized_choice_text(label)
            if not normalized_label:
                continue
            if label.isascii():
                pattern = r'(?<!\w)' + re.escape(normalized_label) + r'(?!\w)'
                spans = [(match.start(), match.end()) for match in re.finditer(pattern, normalized_answer)]
            else:
                spans = []
                start = normalized_answer.find(normalized_label)
                while start >= 0:
                    spans.append((start, start + len(normalized_label)))
                    start = normalized_answer.find(normalized_label, start + 1)
            matches.extend((option, start, end) for start, end in spans)

    distinct_matches = [
        match for match in matches
        if not any(
            other[0] != match[0]
            and other[1] <= match[1]
            and other[2] >= match[2]
            and (other[1], other[2]) != (match[1], match[2])
            for other in matches
        )
    ]
    matched_options = {match[0] for match in distinct_matches}
    return matched_options.pop() if len(matched_options) == 1 else None


def _parse_answer(field, answer, options=None, language='English'):
    answer = answer.strip()
    if not answer:
        return None, translate('voice_error_empty')

    if field in ('farmer_name',):
        return answer, None

    if options is not None:
        value = _choice_matches(answer, options, field)
        if value is not None:
            return value, None
        return None, translate('voice_error_choice')

    value = _spoken_number(answer, language)
    if value is None:
        return None, translate('voice_error_number')

    minimum, maximum = _NUMERIC_RANGES[field]
    if not minimum <= value <= maximum:
        return None, translate('voice_error_range').format(minimum=minimum, maximum=maximum)
    step = _NUMERIC_STEPS.get(field)
    if step is not None and not math.isclose(
        (value - minimum) / step,
        round((value - minimum) / step),
        rel_tol=0,
        abs_tol=1e-8,
    ):
        return None, translate('voice_error_step').format(step=format(step, 'g'))
    return value, None


def _answer_step(field, answer, options, language):
    value, error = _parse_answer(field, answer, options, language)
    if error:
        st.error(error)
        return False
    st.session_state.voice_answers[field] = value
    st.session_state.voice_voice_error = None
    st.session_state.voice_last_transcript = None
    return True


def _factor_text(factor):
    factor_name = translate('voice_factor_' + factor['factor'])
    if factor['factor'] in ('season', 'soil'):
        actual = _choice_label(factor['factor'], factor['actual'])
        expected = ', '.join(
            _choice_label(factor['factor'], item) for item in factor['expected']
        )
    else:
        unit = ' mm' if factor['factor'] == 'rainfall' else ' °C'
        actual = str(factor['actual']) + unit
        expected = '{}–{}{}'.format(factor['expected'][0], factor['expected'][1], unit)

    key = 'voice_factor_match' if factor['matches'] else 'voice_factor_mismatch'
    return translate(key).format(
        factor=factor_name,
        actual=actual,
        expected=expected,
    )


def _build_spoken_summary(input_data, predictions, recommendations, suitability):
    demand = translate('forecast_demand_' + predictions['demand_prediction'].lower())
    risk = translate('forecast_risk_' + predictions['risk_level'].lower())
    summary = translate('voice_result_summary').format(
        yield_value=predictions['predicted_yield'],
        demand=demand,
        risk=risk,
        crop=_choice_label('crop_type', input_data['crop_type']),
        score=suitability['score'],
    )
    advice = ' '.join(
        translate_text_or_key(item['message']) for item in recommendations
    )
    return '{} {} {}'.format(
        summary,
        ' '.join(_factor_text(item) for item in suitability['factors']),
        translate('voice_market_disclaimer') + ' ' + advice,
    )


def _render_results(result):
    input_data = result['input_data']
    predictions = result['predictions']
    recommendations = result['recommendations']
    suitability = assess_crop_suitability(input_data)
    language = st.session_state.get('language', 'English')
    spoken_summary = _build_spoken_summary(
        input_data, predictions, recommendations, suitability
    )
    if result.get('speech_language') != language:
        result.pop('speech_audio', None)
        result.pop('speech_language', None)

    st.markdown('---')
    st.subheader(translate('voice_results_title'))
    _render_conversation(_question_steps(input_data), input_data)
    st.caption(translate('voice_market_disclaimer'))
    columns = st.columns(4)
    values = (
        (translate('forecast_expected_yield_title'), '{} {}'.format(
            predictions['predicted_yield'], translate('unit_tons_per_ha'))),
        (translate('forecast_market_demand_title'), translate(
            'forecast_demand_' + predictions['demand_prediction'].lower())),
        (translate('forecast_risk_level_title'), translate(
            'forecast_risk_' + predictions['risk_level'].lower())),
        (translate('forecast_confidence_title'), '{}%'.format(
            predictions['confidence_score'])),
    )
    for column, (label, value) in zip(columns, values):
        with column:
            st.metric(label, value)

    st.markdown('### ' + translate('voice_suitability_title'))
    st.write(translate('voice_suitability_summary').format(
        crop=_choice_label('crop_type', input_data['crop_type']),
        score=suitability['score'],
        rating=translate(suitability['rating_key']),
    ))
    for factor in suitability['factors']:
        st.write(('✅ ' if factor['matches'] else '⚠️ ') + _factor_text(factor))

    st.markdown('### ' + translate('forecast_recommendations_title'))
    for recommendation in recommendations:
        st.write(
            '**{} · {}** — {}'.format(
                translate_text_or_key(recommendation['category']),
                recommendation['priority'],
                translate_text_or_key(recommendation['message']),
            )
        )

    if st.button(translate('voice_read_results'), key='voice_read_result_button'):
        with st.spinner(translate('voice_speech_model_loading')):
            speech_audio, speech_error = _synthesize_or_report(spoken_summary, language)
        if speech_error:
            st.warning(translate('voice_speech_model_error').format(error=speech_error))
        else:
            result['speech_audio'] = speech_audio
            result['speech_language'] = language

    if result.get('speech_language') == language and result.get('speech_audio'):
        st.audio(base64.b64decode(result['speech_audio'], validate=True), format='audio/wav')


def _render_conversation(steps, answers):
    for field, _, options in steps:
        if field not in answers:
            break
        with st.chat_message('assistant'):
            st.markdown(translate('voice_question_' + field))
        answer = answers[field]
        if options:
            answer = _choice_label(field, answer)
        with st.chat_message('user'):
            st.write(answer)


def render():
    language = st.session_state.get('language', 'English')
    st.title(translate('voice_title'))
    st.write(translate('voice_subtitle'))
    st.info(translate('voice_market_disclaimer'))

    if 'voice_answers' not in st.session_state:
        st.session_state.voice_answers = {}
    if 'voice_result' not in st.session_state:
        st.session_state.voice_result = None
    if 'voice_last_event' not in st.session_state:
        st.session_state.voice_last_event = None
    if 'voice_voice_error' not in st.session_state:
        st.session_state.voice_voice_error = None
    if 'voice_last_transcript' not in st.session_state:
        st.session_state.voice_last_transcript = None

    if st.session_state.voice_result:
        _render_results(st.session_state.voice_result)
        if st.button(translate('voice_start_over'), key='voice_start_over_result'):
            st.session_state.voice_answers = {}
            st.session_state.voice_result = None
            st.session_state.voice_last_event = None
            st.rerun()
        return

    st.warning(translate('voice_privacy_notice'))

    answers = st.session_state.voice_answers
    steps = _question_steps(answers)
    step_index = len(answers)
    _render_conversation(steps, answers)

    if step_index >= len(steps):
        input_data = dict(answers)
        st.success(translate('voice_all_answers'))
        with st.spinner(translate('forecast_loading_text')):
            predictions = get_crop_forecast_model().predict(input_data)
            recommendations = generate_recommendations(input_data, predictions)
            Database().save_prediction({
                **input_data,
                **predictions,
                'recommendations': recommendations,
            })
            st.session_state.voice_result = {
                'input_data': input_data,
                'predictions': predictions,
                'recommendations': recommendations,
            }
        st.rerun()

    field, _, options = steps[step_index]
    question = translate('voice_question_' + field)
    st.progress(step_index / len(steps))
    st.caption(translate('voice_progress').format(
        current=step_index + 1,
        total=len(steps),
    ))
    with st.chat_message('assistant'):
        st.markdown(question)
        if options:
            st.caption(translate('voice_choices').format(
                choices=', '.join(_choice_label(field, option) for option in options)
            ))

    prompt_id = '{}-{}'.format(field, language)

    voice_result = _voice_component(
        promptId=prompt_id,
        voiceEnabled=True,
        languageCode=_SPEECH_LANGUAGES.get(language, 'en-IN'),
        talkLabel=translate('voice_talk_button'),
        stopLabel=translate('voice_stop_recording'),
        readyText=translate('voice_ready'),
        listeningText=translate('voice_listening'),
        transcribingText=translate('voice_transcribing'),
        recordingUnsupportedText=translate('voice_recording_unsupported'),
        microphoneDeniedText=translate('voice_microphone_denied'),
        microphoneSecureContextText=translate('voice_microphone_insecure'),
        microphoneMissingText=translate('voice_microphone_missing'),
        voiceErrorText=translate('voice_error_voice'),
        key='farmer_voice_question',
    )
    if (
        isinstance(voice_result, dict)
        and voice_result.get('eventId') != st.session_state.voice_last_event
    ):
        st.session_state.voice_last_event = voice_result.get('eventId')
        st.session_state.voice_last_transcript = None
        st.session_state.voice_voice_error = None
        transcript = voice_result.get('transcript')
        if not isinstance(transcript, str) or not transcript.strip():
            st.session_state.voice_voice_error = translate('voice_error_no_speech')
        else:
            transcript = transcript.strip()
            st.session_state.voice_last_transcript = transcript
            value, error = _parse_answer(field, transcript, options, language)
            if error:
                st.session_state.voice_voice_error = error
            else:
                st.session_state.voice_answers[field] = value
                st.session_state.voice_voice_error = None
                st.session_state.voice_last_transcript = None
                st.rerun()
    if st.session_state.voice_voice_error:
        st.error(st.session_state.voice_voice_error)
    if st.session_state.voice_last_transcript:
        st.caption(translate('voice_heard_text').format(
            transcript=st.session_state.voice_last_transcript,
        ))

    with st.form('voice_answer_form_' + field):
        answer = st.text_input(translate('voice_answer_label'), key='voice_answer_' + field)
        submitted = st.form_submit_button(translate('voice_submit_answer'))
    if submitted and _answer_step(field, answer, options, language):
        st.rerun()

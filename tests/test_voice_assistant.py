import unittest
from unittest.mock import patch

from pages.voice_assistant import _parse_answer
from utils import ml_model


class VoiceAnswerParsingTests(unittest.TestCase):
    def test_choice_can_be_spoken_in_a_sentence(self):
        with patch('pages.voice_assistant.translate', side_effect=lambda key: key):
            self.assertEqual(
                _parse_answer(
                    'crop_type',
                    'I want to grow rice',
                    ['Rice', 'Wheat', 'Maize', 'Millet', 'Sorghum', 'Pulses'],
                ),
                ('Rice', None),
            )

    def test_rejects_multiple_spoken_choices(self):
        with patch('pages.voice_assistant.translate', side_effect=lambda key: key):
            value, error = _parse_answer(
                'crop_type',
                'rice and wheat',
                ['Rice', 'Wheat', 'Maize', 'Millet', 'Sorghum', 'Pulses'],
            )
        self.assertIsNone(value)
        self.assertIsNotNone(error)

    def test_prefers_longer_telugu_choice_when_labels_overlap(self):
        labels = {
            'forecast_crop_maize': 'మొక్కజొన్న',
            'forecast_crop_sorghum': 'జొన్న',
        }
        with patch(
            'pages.voice_assistant.translate',
            side_effect=lambda key: labels.get(key, key),
        ):
            self.assertEqual(
                _parse_answer(
                    'crop_type',
                    'నేను మొక్కజొన్న వేస్తాను',
                    ['Maize', 'Sorghum'],
                    'Telugu',
                ),
                ('Maize', None),
            )

    def test_parses_spoken_decimal_and_local_language_number(self):
        self.assertEqual(
            _parse_answer('farm_area', 'my farm is two point five hectares', language='English'),
            (2.5, None),
        )
        self.assertEqual(
            _parse_answer('rainfall', 'one thousand two hundred millimeters', language='English'),
            (1200.0, None),
        )
        self.assertEqual(
            _parse_answer('farm_area', 'రెండు హెక్టార్లు', language='Telugu'),
            (2.0, None),
        )
        self.assertEqual(
            _parse_answer('humidity', 'sixty five', language='English'),
            (65, None),
        )
        value, error = _parse_answer('humidity', 'sixty seven', language='English')
        self.assertIsNone(value)
        self.assertIn('5', error)


class SharedForecastModelTests(unittest.TestCase):
    def tearDown(self):
        ml_model.get_crop_forecast_model.cache_clear()

    def test_model_is_loaded_once_for_both_forecast_flows(self):
        ml_model.get_crop_forecast_model.cache_clear()
        with patch.object(ml_model, 'CropForecastModel') as model_factory:
            model = object()
            model_factory.return_value = model

            self.assertIs(ml_model.get_crop_forecast_model(), model)
            self.assertIs(ml_model.get_crop_forecast_model(), model)

        model_factory.assert_called_once_with(force_retrain=False)


if __name__ == '__main__':
    unittest.main()

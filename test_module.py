import unittest
import medical_data_visualizer
import matplotlib as mpl

class MedicalDataVisualizerTestCase(unittest.TestCase):
    def setUp(self):
        self.char_plot = medical_data_visualizer.draw_cat_plot()
        self.heat_map = medical_data_visualizer.draw_heat_map()

    def test_categorical_plot_title(self):
        # Verifica la presenza di due pannelli per cardio=0 e cardio=1
        actual = len(self.char_plot.axes)
        expected = 2
        self.assertEqual(actual, expected, "Expected 2 plots in catplot.")

    def test_heat_map_labels(self):
        actual = [label.get_text() for label in self.heat_map.axes[0].get_xticklabels()]
        expected = ['id', 'age', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo', 'cholesterol', 'gluc', 'smoke', 'alco', 'active', 'cardio', 'overweight']
        self.assertEqual(actual, expected, "Expected heat map labels to match dataset columns.")

if __name__ == "__main__":
    unittest.main()
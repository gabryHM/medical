import medical_data_visualizer
import unittest

# Esegue le funzioni per generare le immagini dei grafici localmente
print("Generazione dei grafici in corso...")
medical_data_visualizer.draw_cat_plot()
medical_data_visualizer.draw_heat_map()
print("Grafici salvati come 'catplot.png' e 'heatmap.png'!")

print("\n" + "="*50 + "\nAvvio dei test automatici:\n" + "="*50)

# Avvia i test contenuti in test_module.py
from test_module import MedicalDataVisualizerTestCase
unittest.main()
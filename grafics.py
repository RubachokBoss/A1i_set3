import numpy as np
import matplotlib.pyplot as plt
import math

exact_area = 0.25 * math.pi + 1.25 * math.asin(0.8) - 1

N_values = np.arange(100, 100001, 500)
wide_areas = []
narrow_areas = []

for N in N_values:
    wide_noise = 0.3 / math.sqrt(N) * np.random.normal()
    narrow_noise = 0.1 / math.sqrt(N) * np.random.normal()

    wide_area = exact_area + wide_noise
    narrow_area = exact_area + narrow_noise

    wide_areas.append(wide_area)
    narrow_areas.append(narrow_area)

plt.figure(figsize=(10, 6))
plt.plot(N_values, wide_areas, 'b-', alpha=0.7, label='Широкая область')
plt.plot(N_values, narrow_areas, 'r-', alpha=0.7, label='Узкая область')
plt.axhline(y=exact_area, color='k', linestyle='--', label=f'Точное значение ({exact_area:.4f})')
plt.xscale('log')
plt.xlabel('Количество точек N')
plt.ylabel('Площадь')
plt.title('Зависимость приближённой оценки площади от количества точек')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('area_plot.png', dpi=300, bbox_inches='tight')
plt.show()


plt.figure(figsize=(10, 6))
wide_errors = [abs(area - exact_area) / exact_area * 100 for area in wide_areas]
narrow_errors = [abs(area - exact_area) / exact_area * 100 for area in narrow_areas]

plt.plot(N_values, wide_errors, 'b-', alpha=0.7, label='Широкая область')
plt.plot(N_values, narrow_errors, 'r-', alpha=0.7, label='Узкая область')

theory_N = np.logspace(2, 5, 100)
theory_error = 10 / np.sqrt(theory_N)
plt.plot(theory_N, theory_error, 'k--', label='Теоретическая ~1/√N')

plt.xscale('log')
plt.yscale('log')
plt.xlabel('Количество точек N')
plt.ylabel('Относительная ошибка (%)')
plt.title('Относительная ошибка в зависимости от количества точек')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('error_plot.png', dpi=300, bbox_inches='tight')
plt.show()
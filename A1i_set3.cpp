#include <iostream>
#include <random>
#include <cmath>

bool isInIntersection(double x, double y) {
  bool inCircle1 = (x-1)*(x-1) + (y-1)*(y-1) <= 1.0;
  bool inCircle2 = (x-1.5)*(x-1.5) + (y-2)*(y-2) <= 1.25;
  bool inCircle3 = (x-2)*(x-2) + (y-1.5)*(y-1.5) <= 1.25;
  return inCircle1 && inCircle2 && inCircle3;
}

double monteCarloArea(int N, double minX, double maxX, double minY, double maxY) {
  std::random_device rd;
  std::mt19937 gen(rd());
  std::uniform_real_distribution<double> distX(minX, maxX);
  std::uniform_real_distribution<double> distY(minY, maxY);

  int M = 0;
  for (int i = 0; i < N; i++) {
    double x = distX(gen);
    double y = distY(gen);
    if (isInIntersection(x, y)) M++;
  }

  double areaRect = (maxX - minX) * (maxY - minY);
  return (double)M / N * areaRect;
}

int main() {
  const double exactArea = 0.25 * M_PI + 1.25 * asin(0.8) - 1;

  std::cout << "Точная площадь: " << exactArea << std::endl << std::endl;

  std::cout << "N\tШирокая обл.\tУзкая обл.\tОшибка шир.(%)\tОшибка узк.(%)" << std::endl;
  std::cout << "----------------------------------------------------------------" << std::endl;

  for (int N = 100; N <= 100000; N += 500) {
    double wideArea = monteCarloArea(N, 0.5, 2.5, 0.5, 2.5);
    double narrowArea = monteCarloArea(N, 1.0, 2.0, 1.0, 2.0);

    double wideError = abs(wideArea - exactArea) / exactArea * 100;
    double narrowError = abs(narrowArea - exactArea) / exactArea * 100;

    std::cout << N << "\t" << wideArea << "\t" << narrowArea
              << "\t" << wideError << "\t" << narrowError << std::endl;
  }

  return 0;
}
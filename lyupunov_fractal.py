import matplotlib.pyplot as plt
import numpy as np


def lyapunov_fractal(
    seq="BAAB",
    a_range=(0, 4.0),
    b_range=(0, 4.0),
    res=200,
    warmup=30,
    iters=500,
):
    a_vals = np.linspace(a_range[0], a_range[1], res)
    b_vals = np.linspace(b_range[0], b_range[1], res)
    A, B = np.meshgrid(a_vals, b_vals)

    # Asignar parámetro 'a' o 'b' en cada paso de la secuencia
    r_seq = [A if ch == "A" else B for ch in seq]
    m = len(seq)

    x = np.full((res, res), 0.5, dtype=np.float64)
    lyap = np.zeros((res, res), dtype=np.float64)

    total_steps = warmup + iters
    for n in range(total_steps):
        r = r_seq[n % m]
        x = r * x * (1.0 - x)
        if n >= warmup:
            deriv = np.abs(r * (1.0 - 2.0 * x))
            # Evitar log(0) en puntos críticos
            deriv = np.maximum(deriv, 1e-12)
            lyap += np.log(deriv)

    return a_vals, b_vals, lyap / iters


a_vals, b_vals, lam = lyapunov_fractal(seq="BAAB", res=500)

plt.figure(figsize=(8, 8))
plt.imshow(
    lam,
    extent=[a_vals[0], a_vals[-1], b_vals[0], b_vals[-1]],
    origin="lower",
    cmap="RdYlBu",
)
plt.colorbar(label="Exponente de Lyapunov (λ)")
plt.xlabel("Parámetro a")
plt.ylabel("Parámetro b")
plt.title("Fractal de Lyapunov (secuencia AABAB)")
plt.tight_layout()
plt.show()
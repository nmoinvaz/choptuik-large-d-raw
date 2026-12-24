import sys
sys.argv = ["x", "/home/nathan/Source/out-361nk/ref_nk/first21.npz"]
src = open("forecast_norms.py").read().split('print("rho |')[0]
exec(src)
rho = 41 / 1024; nY, nc, nW, nG, top, _ = algebra(rho, 46, 21)
print("first, rho 41/1024:", nY, nc, nW, nG)
J_ = 50; hj = nc ** 2 / rho / (2 * J_ + 3) + rho / 2 * nY / (J_ + 3) * (nc * nW / rho + nG) / (2 * J_ + 5); print("high-power", hj, "(nk_point 0.6014)")
M2 = 85; k = M2 // 2; a = (M2 + 2 - k) * w; g = 1 / (2 * a) + 1 / a ** 2
print("high-harm", g * (nc ** 2 / rho + nc * nW * nY / 2 + rho * nY * nG / 2), "(nk_point 0.5477)")

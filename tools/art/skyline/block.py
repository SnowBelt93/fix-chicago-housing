"""Cuts the footer's block (street.py's layers + downtown from the west, compd.py) into shape/art/block/. Run in the folder that holds the renders: python3 block.py <repo>"""
import cv2, numpy as np, os, sys
O = os.path.join(sys.argv[1], 'shape', 'art', 'block'); os.makedirs(O, exist_ok=True)
rd = lambda n: cv2.imread(n, cv2.IMREAD_UNCHANGED)
def put(n, i, q): cv2.imwrite(os.path.join(O, n + '.webp'), i, [cv2.IMWRITE_WEBP_QUALITY, q]); print(n, i.shape[1], i.shape[0], os.path.getsize(os.path.join(O, n + '.webp')))
def fit(i): a = i[..., 3] > 8; y = np.where(a.any(1))[0]; x = np.where(a.any(0))[0]; return i[y[0]:y[-1] + 1, x[0]:x[-1] + 1]
put('front', rd('Df.png')[:580], 84); put('back', rd('Db.png')[:580], 80); put('west', rd('Dw_.png'), 78)
put('train', fit(rd('Dt.png')), 84); put('bus', fit(rd('Dbus.png')), 84); put('car', fit(rd('Dcar.png')), 84)

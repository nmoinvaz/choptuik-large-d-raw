#!/usr/bin/env python3
"""ocr_pdf.py in.pdf out.txt first last: OCR pages first..last (1-based) with PyMuPDF and rapidocr. Run with python -I."""
import sys, fitz, numpy as np
from rapidocr_onnxruntime import RapidOCR
src, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
doc = fitz.open(src); ocr = RapidOCR(); f = open(out, "w")
print("pages", len(doc), "text layer chars on p1:", len(doc[0].get_text()))
for i in range(a - 1, min(b, len(doc))):
    pix = doc[i].get_pixmap(dpi=200); img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
    res, _ = ocr(img[:, :, :3] if pix.n >= 3 else img)
    lines = [] if not res else [r[1] for r in sorted(res, key=lambda r: (round(r[0][0][1] / 15), r[0][0][0]))]
    f.write(f"\n=== page {i+1} ===\n" + "\n".join(lines)); f.flush()

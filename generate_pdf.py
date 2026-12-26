import sys

def create_pdf(filename):
    # Minimal standard PDF with text and rectangles
    content = """BT
/F1 24 Tf
50 720 Td
(NumberScanner - App Review Demo Test Sheet) Tj
ET

BT
/F2 12 Tf
50 680 Td
(Follow these instructions to test the OCR scanning feature:) Tj
ET

BT
/F2 11 Tf
60 655 Td
(1. Open NumberScanner and grant Camera permission.) Tj
0 -18 Td
(2. Point the camera viewfinder at any of the numbers printed below.) Tj
0 -18 Td
(3. The app will immediately recognize the digits using OCR and generate an EAN-13 barcode.) Tj
ET

% Box 1
0.2 0.5 0.9 rg
50 540 500 65 re
f
1 1 1 rg
60 550 480 45 re
f

BT
/F2 10 Tf
0.4 0.4 0.4 rg
70 580 Td
(SAMPLE 1 - STANDARD 13-DIGIT EAN CODE:) Tj
ET

BT
/F3 28 Tf
0 0 0 rg
70 555 Td
(8690123456785) Tj
ET

% Box 2
0.2 0.5 0.9 rg
50 450 500 65 re
f
1 1 1 rg
60 460 480 45 re
f

BT
/F2 10 Tf
0.4 0.4 0.4 rg
70 490 Td
(SAMPLE 2 - ALTERNATIVE 13-DIGIT NUMBER:) Tj
ET

BT
/F3 28 Tf
0 0 0 rg
70 465 Td
(9780201379624) Tj
ET

% Box 3
0.2 0.5 0.9 rg
50 360 500 65 re
f
1 1 1 rg
60 370 480 45 re
f

BT
/F2 10 Tf
0.4 0.4 0.4 rg
70 400 Td
(SAMPLE 3 - 12-DIGIT UPC SEQUENCE:) Tj
ET

BT
/F3 28 Tf
0 0 0 rg
70 375 Td
(012345678905) Tj
ET

% Footer Note
BT
/F2 10 Tf
0.5 0.5 0.5 rg
50 310 Td
(Note: You can point the camera at this screen or print this sheet.) Tj
ET
"""
    stream_len = len(content.encode('utf-8'))
    
    objects = []
    
    # Obj 1: Catalog
    objects.append("1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj")
    
    # Obj 2: Pages
    objects.append("2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj")
    
    # Obj 3: Page
    objects.append("""3 0 obj
<<
  /Type /Page
  /Parent 2 0 R
  /MediaBox [0 0 612 792]
  /Contents 4 0 R
  /Resources <<
    /Font <<
      /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>
      /F2 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>
      /F3 << /Type /Font /Subtype /Type1 /BaseFont /Courier-Bold >>
    >>
  >>
>>
endobj""")

    # Obj 4: Contents
    objects.append(f"""4 0 obj
<< /Length {stream_len} >>
stream
{content}
endstream
endobj""")

    # Build PDF
    pdf_parts = ["%PDF-1.4\n"]
    offsets = []
    current_offset = len(pdf_parts[0].encode('utf-8'))

    for obj in objects:
        offsets.append(current_offset)
        obj_bytes = (obj + "\n").encode('utf-8')
        pdf_parts.append(obj + "\n")
        current_offset += len(obj_bytes)

    xref_offset = current_offset
    xref = [f"xref\n0 {len(objects) + 1}\n", "0000000000 65535 f \n"]
    for off in offsets:
        xref.append(f"{off:010d} 00000 n \n")

    pdf_parts.extend(xref)
    trailer = f"""trailer
<<
  /Size {len(objects) + 1}
  /Root 1 0 R
>>
startxref
{xref_offset}
%%EOF
"""
    pdf_parts.append(trailer)

    with open(filename, 'wb') as f:
        f.write("".join(pdf_parts).encode('utf-8'))
    print(f"Created {filename}")

if __name__ == "__main__":
    create_pdf("/Users/osmanak/Documents/NumberScanner/NumberScanner_Demo_Test_Sheet.pdf")

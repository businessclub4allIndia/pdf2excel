import sys
return pages_text


def ocr_pdf_to_dataframes(self, pdf_path: str):
if not (HAVE_PDF2IMAGE and HAVE_PYTESSERACT):
return []
dfs = []
try:
images = convert_from_path(pdf_path)
for i, img in enumerate(images):
# Basic OCR to TSV
tsv = pytesseract.image_to_data(img, output_type='data.frame')
# Keep words with confidence
try:
tsv = tsv[tsv['conf'].astype(float) > 0]
except Exception:
pass
# For simplicity, dump columns: left, top, text
slim = tsv[['left', 'top', 'text']].fillna("") if 'left' in tsv else pd.DataFrame({'text': [""]})
dfs.append(slim)
except Exception as e:
print("OCR error:", e)
return dfs




class MainWindow(QMainWindow):
def __init__(self):
super().__init__()
self.setWindowTitle(APP_TITLE)
self.resize(820, 560)


central = QtWidgets.QWidget()
self.setCentralWidget(central)
layout = QtWidgets.QVBoxLayout(central)


# Top controls
top = QtWidgets.QHBoxLayout()
self.btn_add = QPushButton("Add PDFs…")
self.btn_out = QPushButton("Choose Output Folder…")
self.chk_ocr = QCheckBox("Enable OCR for scanned PDFs (requires Tesseract + Poppler)")
top.addWidget(self.btn_add)
top.addWidget(self.btn_out)
top.addWidget(self.chk_ocr)
layout.addLayout(top)


# List of files
self.list_files = QListWidget()
self.list_files.setSelectionMode(QtWidgets.QAbstractItemView.ExtendedSelection)
self.list_files.setAcceptDrops(True)
self.list_files.setDragDropMode(QtWidgets.QAbstractItemView.DropOnly)
layout.addWidget(self.list_files)


# Status + progress
bottom = QtWidgets.QHBoxLayout()
self.lbl_status = QLabel("Ready.")
self.progress = QProgressBar()
self.progress.setValue(0)
bottom.addWidget(self.lbl_status, 4)
bottom.addWidget(self.progress, 1)
layout.addLayout(bottom)

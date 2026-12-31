import sys
from PyQt5.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,
                             QSpinBox,QDoubleSpinBox,QGraphicsView,QGraphicsScene)
from PyQt5.QtGui import QColor,QPen
from transfer import curve,errors
from mismatch import draw

app = QApplication(sys.argv)
w = QWidget()
w.setWindowTitle("DAC-Ladder")
w.setStyleSheet("QWidget {background:#102033;color:#edf4ff;font:17px sans-serif}"
                "QAbstractSpinBox {background:#294361;padding:5px}")
layout = QVBoxLayout(w)
layout.setContentsMargins(25,25,25,25)
layout.addWidget(QLabel("<h2>DAC-Ladder &nbsp; / &nbsp; 8-bit R–2R simulation</h2>"))
row = QHBoxLayout()
layout.addLayout(row)
pct,seed = QDoubleSpinBox(),QSpinBox()
for title,box,limit,value in [('Tolerance ± %',pct,5,1),('Seed',seed,9999,107)]:
    row.addWidget(QLabel(title))
    box.setRange(0,limit)
    box.setValue(value)
    row.addWidget(box)
pct.setSingleStep(.1)
scene = QGraphicsScene(0,0,950,380)
view = QGraphicsView(scene)
view.setMinimumSize(965,395)
layout.addWidget(view)
status = QLabel()
layout.addWidget(status)


def label(x,y,s):
    item = scene.addSimpleText(s)
    item.setBrush(QColor('#d6e6fa'))
    item.setPos(x,y)


def refresh():
    scene.clear()
    y = curve(draw(8,pct.value(),seed.value()))
    a,b = errors(y)
    for name,data,base,color in [('INL',a,96,'#56dec8'),('DNL',b,270,'#ffbe61')]:
        scale = max(1,max(map(abs,data)))
        label(5,base-12,name)
        for sign in (-1,0,1):
            h = base-sign*68
            label(58,h-10,f'{sign*scale:.2f}')
            scene.addLine(120,h,936,h,QPen(QColor('#385069')))
        for i in range(1,len(data)):
            x = 120+i*3.2
            scene.addLine(x-3.2,base-68*data[i-1]/scale,x,base-68*data[i]/scale,
                          QPen(QColor(color),2))
    label(4,350,'LSB')
    for k in (0,64,128,192,255):
        label(112+k*3.2,350,str(k))
    k = b.index(min(b))
    status.setText(f'Minimum step   {k} → {k+1}      {y[k]:.6f} → {y[k+1]:.6f} V'
                   f'      DNL {b[k]:+.3f} LSB      '+('REVERSAL' if b[k]<-1 else 'No reversal'))


for box in (seed,pct):
    box.valueChanged.connect(refresh)
refresh()
w.show()
if __name__ == '__main__':
    if '--capture' in sys.argv:
        app.processEvents()
        w.grab().save('DAC-Ladder.png')
    else:
        app.exec_()

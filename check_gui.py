import os
os.environ['QT_QPA_PLATFORM']='offscreen'
import viewer as ui
assert 'REVERSAL' in ui.status.text()
ui.pct.setValue(.1)
assert 'No reversal' in ui.status.text()
ui.seed.setValue(0)
ui.pct.setValue(0)
assert 'No reversal' in ui.status.text()
print('Qt controls passed')

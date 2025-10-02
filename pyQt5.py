'''
First PyQt5 (PySide5) app

Created by Faizan Patel OCT 25

Note - no apparent distro for PySide 6 via pip - so cant install to use with Thonny, yet.

This will also run with Win11, assuming the PyQt5 lib files are installed with Thonny

resource - raspberrytips.com/pyqt-on-raspberry-pi

*****
      To begin run this script as is - after running the code, add comments to these
      uncommented lines (not the from or import), describing what happens
      
      Upload the completed code with comments to your github, provide the url in the DC Connect assignment box
*****
'''

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
import sys



app = QApplication([])
win = QMainWindow()

#Now Uncomment this 2nd section and test - state what each line does with comments
win.setWindowTitle("A windows thing") ##  set the Window Title "A windows thing"
win.resize(500, 500) ## Resize the window to 500 pixels wide and 500 pixels tall
win.move(400,200) ## move the window coordinates (400,200) on the screen 


#Now uncomment this 3rd section and test - state what each line does with comments in these lines
label = QLabel("Some text", win) ### Create a label widget with the text "Some text" 
label.move(50, 100) ### Move the label to position (50, 100) within the main window

#Now uncomment the 4th section and test - state what each line does with comments in these lines
def clickMethod():
    print("Button clicked")

button = QPushButton("Click here", win) #### Create a QPushButton widget with the text "Click here" inside the main window
button.move(20,40) ####  Position the button at (20, 40) within the main window
button.clicked.connect(clickMethod) ####  Connect the button's clicked signal to the clickMethod function


win.show()

sys.exit(app.exec_())


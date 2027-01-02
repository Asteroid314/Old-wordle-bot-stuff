from Game.game import *

def testWordle(instance : WorldleGame):
    wordleInstance = instance
    
    with open(r'C:\Users\henry\Desktop\WordleBot\Tests\wordletests.txt', 'r') as TestsFile:
        lines = TestsFile.realines()
        
    wordleInstance.
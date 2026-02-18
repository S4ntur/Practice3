class StringHandler:
    def getStrign(self):
        self.word = input()
    def printString(self):
        print(self.word.upper())
res = StringHandler()
res.getStrign()
res.printString()
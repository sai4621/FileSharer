class decoder:
    def program(self, dict):
        self.messages = {}

    def ProcessSample(self, sequence_number, character):
        if character == '-':
            if sequence_number in self.messages:
                message = self.messages[sequence_number]
                del self.messages[sequence_number]
                self.OnMessageComplete(message)
        else:
            if sequence_number not in self.messages:
                self.messages[sequence_number] = ""
            self.messages[sequence_number] += character

    def OnMessageComplete(self, message):
        print("Message completed:", message)



for sequence_number, character in samples:
    decoder.ProcessSample(sequence_number, character)

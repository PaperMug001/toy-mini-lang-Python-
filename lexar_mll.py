class Lexar:
    def __init__(self, source_code: str):
        self.code = source_code
        self.tokens = []
        self.cursor = 0
        self.state = None

    def tokinize(self):
        while self.cursor < len(self.code): # loop over the code
            if self.code[self.cursor].isspace(): # skip the whitespace
                self.cursor += 1
                continue

            # Match the words
            if self.code[self.cursor].isalpha():
                word = ''
                # collect the word
                while self.cursor < len(self.code) and self.code[self.cursor].isalpha():
                    word += self.code[self.cursor]
                    self.cursor += 1
                
                # match
                if word == 'MAKE':
                    self.tokens.append({'type': 'KEYWORD', 'value': word})
                    self.state = 'AFTER_MAKE'
                    continue
                if self.state == 'AFTER_MAKE':
                    if word == 'POINT':
                        self.tokens.append({'type': 'TYPE', 'value': word})
                        self.state = 'AFTER_POINT'
                        continue
                if self.state == 'AFTER_ANGLE':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': word})
                    self.state = 'AFTER_ORIGIN'
                    continue
                if self.state == 'AFTER_ORIGIN':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': word})
                    self.state = None
                    continue

                if word == 'DEL':
                    self.tokens.append({'type': 'KEYWORD', 'value': word})
                    self.state = 'AFTER_DEL'
                    continue
                if self.state == 'AFTER_DEL':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': word})
                    self.state = None
                    continue
                
                if word == 'CO':
                    self.tokens.append({'type': 'KEYWORD', 'value': word})
                    self.state = 'AFTER_CO'
                    continue
                if self.state == 'AFTER_CO':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': word})
                    self.state = None
                    continue
                # self.tokens.append({'type': 'TEXT', 'value': word})
                
            if self.code[self.cursor].isdigit():
                number = ''
                while self.cursor < len(self.code) and self.code[self.cursor].isdigit():
                    number += self.code[self.cursor] # 
                    self.cursor += 1
                
                if self.state == 'AFTER_POINT':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': number})
                    self.state = 'AFTER_DISTANCE'
                    continue
                if self.state == 'AFTER_DISTANCE':
                    self.tokens.append({'type': 'IDENTIFIER', 'value': number})
                    self.state = 'AFTER_ANGLE'
                    continue
                # self.tokens.append({'type': 'NUMBER', 'value': number})
            self.cursor += 1 # Skip unknown chars
        return self.tokens
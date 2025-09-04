class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current_token_index = 0
    
    # Helper functions
    def current_token(self):
        return self.tokens[self.current_token_index]
    
    def consume(self,expected_type):
        if self.current_token()['type'] != expected_type:
            raise TypeError(f"Expected {expected_type} but got {self.current_token()['type']}")
        self.current_token_index += 1
    
    # Parsing
    def parse_make_statement(self): # a bunch of sqeunce
        node = {}
        self.consume('KEYWORD')
        node['name'] = 'MakeStatement'

        c_t = self.current_token()['value']
        self.consume('TYPE')
        node['type'] = c_t

        identifiers = ['distance', 'angle', 'origin', 'point_name']
        for i in range(4):
            c_t = self.current_token()['value']
            self.consume('IDENTIFIER')
            node[identifiers[i]] = c_t
        
        return node
    
    def parse_del_statement(self):
        node = {}
        self.consume('KEYWORD')
        node['name'] = 'DelStatement'

        c_t = self.current_token()['value']
        self.consume('IDENTIFIER')
        node['identifier'] = c_t

        return node

    def parse_co_statement(self):
        node = {}
        self.consume('KEYWORD')
        node['name'] = 'CoStatemnet'

        c_t = self.current_token()['value']
        self.consume('IDENTIFIER')
        node['identifier'] = c_t

        return node
    
    def parse(self):
        nodes = []
        if self.current_token()['value'] == 'MAKE':
            nodes.append(self.parse_make_statement())
        if self.current_token()['value'] == 'CO':
            nodes.append(self.parse_co_statement())
        if self.current_token()['value'] == 'DEL':
            nodes.append(self.parse_del_statement())
        else:
            raise Exception('Unexpected Token!')

        return nodes

from revlpos import RelvPos

class Interpreter(RelvPos):
    def __init__(self, ast):
        super().__init__()  # <-- this initializes self.origin and self.objects
        self.ast = ast
        self.env = {}
    
    def evalute(self):
        for node in self.ast: # loop through each node
            if node['name'] == 'MakeStatement':
                if node['type'] == 'POINT':
                    self.create_point(int(node['distance']), int(node['angle']), node['point_name'], node['origin'])
                    self.env['objects'] = self.objects # set 
            if node['name'] == 'CoStatement': # add a check if the point actually exists
                self.change_origin(node['identifier'])
                self.env['objects'] = self.objects
            if node['name'] == 'DelStatement':
                self.delete_point(node['identifier'])
                self.env['objects'] = self.objects
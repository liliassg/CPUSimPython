


class Compiler:
    """lowers the tokenized data by lexer, lowers global scope, then functions, then main"""
    def __init__(self):
        self.code = """.arch 32\n"""
        self.data = 4512
        self.variables = {}
        self.mem_idx_pointer = 0
        self.mem_data_pointer = self.data

    def count_memory(self):
        """counts memory indexes for any variable to be +1"""
        self.mem_idx_pointer += 1
        return self.mem_idx_pointer
    def reserve_memory(self, amount):
        """counts memory indexes for data"""
        self.mem_data_pointer += amount
        return self.mem_data_pointer

    def lower_global_scope(self, scope):
        """creates _start and all other global function calls, needed by lower_main()"""
        pass

    def lower_function(self, scope):
        """lower functions. Top -> down"""
        pass

    def register_variable(self, symbol, is_integer:bool=True, length=None):
        """register a variable in dict, if variable is a string or a list, use is_integer=False, length=<amount>"""
        try:
            return self.variables.get(symbol) is not None
        except KeyError:
            if not is_integer:
                self.variables[symbol] = self.reserve_memory(length)
                return True
            self.variables[symbol] = self.count_memory()
            return True

    def lower_main(self, global_scope, expression):
        """lower main function"""
        example = { # like c = a + 30
            "operands": {"memory": 0, "immediate": 30, "register": None},
            "operation:": "add",
            "target": {"memory": 2, "register": None},
            "is_function_call": False,
            "function_data": { "parameters": {"count": None, "data": {}}, "lookup": {"module": None, "fn": None}}
        }
        example2 = {  # like gpu::create(100, y) # y is memory at index 12
            "operands": {"memory": None, "immediate": None, "register": None},
            "operation:": None,
            "target": {"memory": None, "register": None},
            "is_function_call": False,
            "is_builtin": True,
            "function_data": { "parameters": {"count": None, "data": {}}, "global": None},
            "function_data_builtin": { "parameters": {"count": 2, "data": { 0: {"memory": None, "immediate": 100, "register": None}, 1: {"memory": 12, "immediate": None, "register": None} }}, "module": "gpu", "fn": "create"}
        }
        example3 = {  # like my_own_func(30, 20)
            "operands": {"memory": None, "immediate": None, "register": None},
            "operation:": None,
            "target": {"memory": None, "register": None},
            "is_function_call": False,
            "function_data": { "parameters": {"count": 0, "data": {}}, "global": "my_own_func", "builtin": {"module": None, "fn": None}}
        }
"""

#============ Access Modifiers ==================
        # Access modifiers are used to define(set) the visibility or accessibility of class attributes and methods.
        # They determine how the members(attributes & methods) of class can be accessed from outside the class.

        # In python, we have three types of access modifiers:
            1. Public Access Modifier
            2. Protected Access Modifier
            3. Private Access Modifier
    


            #==================== Types of Access Modifers ================
            1. public:  
                #members(attributes and methods) can be accessed from anywhere(inside class and outside the class)
                #example:
                name = "Deepak"
                show()

                Note: these are public attribute and method


            2. private: [prefiexed by double underscore(_ _)]
                #members(attributs and methods) can be accessed only inside that class but not outside the class.
                example:
                __name = "Deepak"
                __show()

            3. protected:  [prefiexed by single underscore(_)]
                #members(attributes and methods) can be accessed only inside that class and its child class but not outside these classes.
                example:
                _name = "Deepak"
                _show()
             
                
            Note: python members(attributes and methods) are not 100% private.
            From outside the class, We can access members(attributes and methods) of class using Name mangling.
            i..e:
            objName._ClassName__attributeName
            objName._ClassName__methodName()



"""        

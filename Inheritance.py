# --------- Inheritons------
# one class to another class

# class Parent:
#     def lands(self):
#         print("10 lands")
# class Child(Parent):
#     def floores(self):
#         print("3 floores")
# obj1=Child()        
# obj=Parent()

# obj.lands()
# obj1.floores()

# -----Types-----
# ----Single------ == same as inhertions

# ------Multilevel------ ==root node to sub node and sub node to root node----
            #  ---- if we crete child obj it will come the parent and grand---

# class grand:
#     def lands(self):
#         print("10 lands")
# class parent(grand):
#     def floores(self):
#         print("5 floores")
# class child(parent):
#     pass
# obj=child()
# obj.lands()
# obj.floores()

# ------Multiple------==root node data and sub node data go to child node ---

# class Root:
#     def root(self):
#         print("fruits")
# class sub:
#     def Sub(self):
#         print("vegtables")
# class child(Root,sub):
#     def Child(self):
#         print("sony")

# obj=child()
# obj.root()
# obj.Child()
# obj.Sub()


# ------Hierarchal--------==rood node data go to to sub nodes-------=--
 # if i create both sub node to object no need to creste the root node----


# class A:
#     def a(self):
#         print("both sub nodes")
# class B(A):
#     def b(self):
#         print("Root node")
# class C(A):
#     def c(self):
#         print("Root node1")
# sub=B()
# obj1=C()
# obj1.a()
# sub.b()
# sub.a()



# -------Hybrid----------==mixing any 2 inheritance
# -------if we mix single and multilevel--------




# -------Method over ridding-----===if we create same method names then it is method over ridding
           #then we can use super()keyword-------


# class A:
#     def b(self):
#         print("method over ridding")
# class B(A):
#     def b(self):
#         print("super key")
        
# class C(B):
#     def b(self):
#         print("use super key")
#         super().b()
# obj=C()
# obj.b()
# obj1=A()
# obj1.b()














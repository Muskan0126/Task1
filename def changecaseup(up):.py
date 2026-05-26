def changecaseup(up):
  def upp(x):
    return up(x).upper()
  return upp
def changecaselo(lo):
  def loo(x):
    return lo(x) + 'abc'
  return loo

@changecaseup
@changecaselo # works bottom to up
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))



print(type(range))
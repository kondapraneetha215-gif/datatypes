Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatypes
>>> a=6
>>> type(a)
<class 'int'>
>>> b=5.6
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d="python"
>>> type(d)
<class 'str'>
>>> e='''codegnan'''
>>> type(e)
<class 'str'>
>>> x=7+9j
>>> type(x)
<class 'complex'>
>>> x=6j+7
>>> type(x)
<class 'complex'>
>>> z=8j
>>> type(z)
<class 'complex'>
>>> d=6+8i
SyntaxError: invalid decimal literal
>>> a=True
>>> type(a)
<class 'bool'>
>>> b=False
>>> type(b)
<class 'bool'>
>>> c="True"
>>> type(c)
<class 'str'>
>>> d="true"
>>> type(d)
<class 'str'>
>>> d=true
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    d=true
NameError: name 'true' is not defined. Did you mean: 'True'?

## 1. problem
```text
As a User
So that I know what I need to do
I want to find out if a string containts the word '#todo'
```

## 2. function signature
```python
"""
 - Parameters: 
   - text, string eg. "#todo buy sparkling water"
 - Returns:
   - True/False , boolean eg. False
 - Side effects: 
   - raises ValueError if string is empty "Text should not be empty!"
"""
def includes_todo(text):
    pass
```

## 3. examples
```python
# scenario 1
includes_todo("#todo choosing a sport") #=> True

# scenario 2
includes_todo("buy sparking water") #=> False

# scenario 3
includes_todo("") #=> ValueError("Text should not be empty!")
```

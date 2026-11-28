test_settings = {'Theme': 'dark',
'Notifications': 'enabled',
'Volume': 'high'}

def add_setting (test_setting,new_setting):
   key , value = new_setting
   key = key.lower()
   value = value.lower()
   if key in test_setting.keys():
       return f"Setting '{key}' already exists! Cannot add a new setting with this name."
   test_setting[key] = value
   return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(test_setting ,updated_setting):
   key , value = updated_setting
   key = key.lower() 
   value = value.lower()
   if key not in test_setting.keys():
      return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
   test_setting[key] = value
   return f"Setting '{key}' updated to '{value}' successfully!"

def delete_setting(test_setting , key):
   
   key= key.lower()
   
   if key not in test_setting.keys():
      return "Setting not found!"
   test_setting.pop(key)
   return f"Setting '{key}' deleted successfully!"

def view_settings(test_setting):
   if test_setting == {}:
      return "No settings available."
   result = "Current User Settings:\n"
   for key , value in test_setting.items():
      result += f"{key.capitalize()}: {value}\n"
   return result


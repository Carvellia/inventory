settings = open('inventory_project/settings.py').read()
settings = settings.replace("'PORT': '3306',}}", "'PORT': '3306',\n    }\n}")
open('inventory_project/settings.py', 'w').write(settings)
print('Done!')
```



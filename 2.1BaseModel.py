from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    is_active: bool = True

#正常创建
user = User(name="张三", age=25)
print(user)


#自动类型转换("25" -> 25)
user2 = User(name="李四", age="30")
print(user2.age)  # 输出: 30(int)
print(type(user2.age))  # 输出: <class 'int'>


#无法转换的类型会抛出异常
try:
    User(name="王五", age="不是数字")
except Exception as e:
    print(e)


#模型实例的常用操作
user = User(name="赵六", age=28)

#1. 访问字段（像普通对象一样）
print(user.name)  # 输出: 赵六
print(user.age)  # 输出: 28

#2.转换为字典
print(user.model_dump())  # 输出: {'name': '赵六', 'age': 28, 'is_active': True}

#3.转换为JSON字符串
print(user.model_dump_json())  # 输出: {"name": "赵六", "age": 28, "is_active": true}

#4.从字典创建模型实例
user3 = User.model_validate({'name': '孙七', 'age': 22})

#5.从JSON字符串创建模型实例
user4 = User.model_validate_json('{"name": "周八", "age": 35}')

#6.查看JSON Schema
print(User.model_json_schema())  
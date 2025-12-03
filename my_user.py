from user import User
from adm import Admin
from privil import Privileges
my_users=Admin("john","mathews","john_mathes","johnmathews@gmail.com","calicut")
my_users.describe_user()
my_users.greet()
my_users.privileges.show_privileges()
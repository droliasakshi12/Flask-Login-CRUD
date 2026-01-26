from flask import Flask ,request
import pymysql  

app=Flask(__name__)
#Connecting to database ....
db = pymysql.connect(host = "localhost",user="root",password="root",database="fashion",port = 3306)
cursor = db.cursor()


@app.route("/")
def home():
    home_html = """
            <!DOCTYPE  html>
            <html>
            <head>
            <title>  HOME PAGE  </title>
            </head>
            </body>
            <center>
            <h1> welcome to our website </h1>
            <a href =  "/customer_form "  class = btn btn-primary > Sign In </a>
            <br>
            <a href =  "/login_form "  class = btn btn-primary > LogIn </a><br>
            <a href = "/insert_product_form" class = btn btn-primary> insert product </a>
            </center>
            </body>
            </html>
            """
    
    return home_html


#creating customer form 
@app.route("/customer_form",methods=['GET'])
def insert_form_html():
    insert_html="""
        <!DOCTYPE html>
        <html>
        <head>
        <title> customer form </title>
        </head>
        <body>
        <center>
        <form action = "/customer"  method = "POST" >
        <table border = '2'>

        <tr>
        <td> 
        name :  <input type="text" name ="cust_name" required>
        </td>
        </tr>

         <tr>
        <td> 
        email:  <input type="text" name ="email" required>
        </td>
        </tr>

         <tr>
        <td> 
        address :  <input type="text" name ="address" required>
        </td>
        </tr>

         <tr>
        <td> 
        contact:  <input type="text" name ="contact" required>
        </td>
        </tr>

         <tr>
        <td> 
        username :  <input type="text" name ="username" required>
        </td>
        </tr>

         <tr>
        <td> 
        password :  <input type="password" name ="password" required>
        </td>
        </tr>

        <tr>
        <td>
        <input type = "submit" name = "customer" >
        </td>
        </tr>
        </table>
        </form>
         <a href =  "/ "  class = btn btn-primary > Back To Home</a>
         <br>
         <a href =  "/login_form "  class = btn btn-primary > LogIn </a>
         <br>
         <a href = "
        </center>
        </body>
        </html>
"""
    return insert_html


#basic customer query 
@app.route("/customer",methods=["POST"])

def insert_query():
    name = request.form.get("cust_name")
    email = request.form.get("email")
    address = request.form.get("address")
    contact = request.form.get("contact")
    username = request.form.get("username")
    password=request.form.get("password")


    customer  = "insert into customer(cust_name,email,address,contact,username,pass) values(%s,%s,%s,%s,%s,%s)"
    

    try:
        cursor.execute(customer,(name,email,address,contact,username,password))
        message = "Data inserted successfully!!"
        db.commit()


    except Exception as e :
        db.rollback()
        message = f"Error {e}"
        raise ValueError (f"Error {e}")
        
    return  message



@app.route("/login_form",methods=['GET'])
def login_users():
    login_html="""
    
    <!DOCTYPE html>
    <html>
    <body>
    <center>
    <form action = "/login" method="POST">
    <table border = '2'>
    <tr>
    <h1> Login </h1>
    </tr>
    <tr>
        <td> 
        username :  <input type="text" name ="username" required>
        </td>
        </tr>

         <tr>
        <td> 
        password :  <input type="password" name ="password" required>
        </td>
        </tr>

        <tr>
        <td>
        <input type = "submit" name = "Login" >
        </td>
        </tr> 
        </form>
        </table>
         <a href =  "/customer_form"  class = btn btn-primary > Sign In </a>
        <br>
        <a href =  "/"  class = btn btn-primary >Back To Home</a>
        </center>
        </body>
        </html>

    """ 
    return login_html




@app.route("/login",methods=["POST"])
def user_login():
    username = request.form.get("username")
    password = request.form.get("password")

    login_query="SELECT * FROM customer WHERE username = %s AND pass = %s"
  
   
    try:
        cursor.execute(login_query,(username , password))
        fetch_login=cursor.fetchone()

        if fetch_login:
            message = "you are successfully logged in !!"
        else:
            message = "Please sign in first "
        db.commit()
    
    
    except Exception as e :
        message =f"Error {e}"
        db.rollback()
    
    login_html = """
        <a href = "/customer_form"  class = btn btn-primary > Sign In </a>
        <br>
        <a href =  "/"  class = btn btn-primary >Back To Home</a>
        <br>
        <a href = "/insert_product_form" class = btn btn-primary> insert product </a>

        """
    
    return message , login_html



@app.route("/insert_product_form",methods=['GET'])
def insert_form():
        insert_form_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <title> Product form </title>
        </head>
        <body>
        <form method = "POST" action = "/insert_product">
        <table border = '2'>
        <tr>
        <td>
           name: <input type = "text" name = "name">
           <a href = "/insert_product"  class = btn btn-primary > insert product </a>
           <a href =  "/customer_form"  class = btn btn-primary > insert customer </a>
        <br>
        <a href =  "/"  class = btn btn-primary >Back To Home</a>
       
        </td>
         </tr>
        </form>
        </table>
        </body>
        </html>

        """
        return insert_form_html

@app.route("/insert_product",methods=['POST'])
def insert():
    hello_html ="""
        <h1> hello welcome to product insert page </h1>
        <a href =  "/insert_product_form"  class = btn btn-primary > insert product </a>
        <br>

            """

    return hello_html



if __name__ == "__main__":

    app.run(debug= True)

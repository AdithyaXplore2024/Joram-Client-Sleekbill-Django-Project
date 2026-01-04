from django.shortcuts import render,HttpResponse,redirect
from . models import Client
from django.contrib import messages #middleware in settings.py

def home(request):
    return render(request,"home.html")

def all_client(request):
    client = Client.objects.all() #SELECT * FROM student --fetch all rows;
    #list-like collection of Student objects(records).
    context = {
        'clients': client
    }
    #Python dictionary that you pass from your Django view to your template.
    return render(request,'viewclient.html',context)

def register(request):
    if request.method == 'POST':
        client_name = request.POST['client_name']
        GSTN_id = request.POST['GSTN_id']
        product_name=request.POST['product_name']
        product_id = request.POST['product_id']
        product_code = request.POST['product_code']
        quantity = request.POST['quantity']
        billing_address = request.POST['billing_address']
        shipping_address = request.POST['shipping_address']
        client_phone = request.POST['client_phone']
        client_email = request.POST['client_email']
        payment_mode = request.POST['payment_mode']
        price = request.POST['price']
        new_client = Client(client_name=client_name, GSTN_id=GSTN_id, product_id=product_id, product_code=product_code, product_name=product_name, quantity=quantity, billing_address=billing_address, shipping_address=shipping_address,client_phone=client_phone,client_email=client_email, payment_mode=payment_mode, price=price)
        new_client.save() #INSERT INTO student (s_name, s_fathername, ...) VALUES ('John', 'Doe', ...);
        #It writes or updates the data in your database.
        messages.success(request,"Client has been added successfully")
        return redirect('reg') #redirect the user’s browser to a different URL or view.

    elif request.method =='GET':
        return render(request,'register.html')
    else:
        return HttpResponse("Exception Occured")


def search_client(request):
    if request.method == 'POST':
       client_name = request.POST['client_name']
       GSTN_id = request.POST['GSTN_id']
       client_email = request.POST['client_email']
       client = Client.objects.all()
       #filter out by field
       if client_name:
            clients = client.filter(client_name__icontains = client_name) #SELECT * FROM student WHERE s_name = 'John';
       if GSTN_id:
            clients = client.filter(GSTN_id__icontains = GSTN_id)
       if client_email:
            clients = client.filter(client_email__icontains = client_email)
       context = {
                'clients': clients
        }

       return render(request, 'viewclient.html', context)

    elif request.method == 'GET':

        return render(request,'search_client.html')
    else:
        return HttpResponse('An exception Occured')

#default argument of stud_id = 0
def delete_client(request, client_id = 0):
    if client_id:
        try:
            client_to_be_removed = Client.objects.get(id=client_id)  #SELECT * FROM student WHERE id = ?;
            client_to_be_removed.delete() #DELETE FROM student WHERE id = ?;

            messages.success(request,"Client has been deleted successfully")
            return redirect('delete_client')

        except:
            return HttpResponse("Please Enter valid student id")
    clients = Client.objects.all()
    context = {
                'clients': clients
        }

    return render(request,'delete_client.html',context)

def update_client(request,id):
    client1 = Client.objects.get(id=id)
    context = {
        "client1":client1,
    }
    return render(request,'update_client_details.html',context)

def CLIENT_UPDATE(request):
        if request.method == 'POST':

          client_id = request.POST.get('client_id')
          client_name = request.POST['client_name']
          GSTN_id = request.POST['GSTN_id']
          product_name = request.POST['product_name']
          product_id = request.POST['product_id']
          product_code = request.POST['product_code']
          quantity = request.POST['quantity']
          billing_address = request.POST['billing_address']
          shipping_address = request.POST['shipping_address']
          client_phone = request.POST['client_phone']
          client_email = request.POST['client_email']
          payment_mode=request.POST['payment_mode']
          price = request.POST['price']

          client1 =Client.objects.get(id=client_id) #SELECT * FROM student WHERE id = ?;
          client1.client_name =client_name
          client1.GSTN_id =GSTN_id
          client1.product_name =product_name
          client1.product_id =product_id
          client1.product_code =product_code
          client1.quantity =quantity
          client1.billing_address =billing_address
          client1.shipping_address =shipping_address
          client1.client_phone =client_phone
          client1.client_email =client_email
          client1.payment_mode =payment_mode
          client1.price=price
          client1.save() #UPDATE student SET s_name = 'New Name',... WHERE id = student_id;
          messages.success(request,"Your client profile has been updated successfully")
          return redirect('delete_client')

        return render(request, 'update_client_details.html')




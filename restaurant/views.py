from django.shortcuts import render
from rest_framework import generics, viewsets
# 1. Permission class ko import karein
from rest_framework.permissions import IsAuthenticated
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer
from django.views.decorators.csrf import csrf_exempt

# Frontend Views (No Security Needed for Public Website) ---
def index(request):
    menu_data = Menu.objects.all()
    return render(request, 'index.html', {'menu': menu_data})

def about(request):
    return render(request, 'about.html')

@csrf_exempt
def book(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        no_of_guests = request.POST.get('no_of_guests')
        booking_date = request.POST.get('booking_date')
        
        Booking.objects.create(
            name=name,
            no_of_guests=no_of_guests,
            booking_date=booking_date
        )
        return render(request, 'index.html', {'message': 'Booking Successful!'})
        
    return render(request, 'book.html')


# --- 🔌 Secure REST API Views (Token Required) ---

class MenuItemsView(generics.ListCreateAPIView):
    # 2. Yeh line check karegi ki user logged in hai ya nahi
    permission_classes = [IsAuthenticated]
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated]
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer



def menu_item_detail(request, pk):
    from django.shortcuts import get_object_or_404
    item = get_object_or_404(Menu, pk=pk)
    return render(request, 'menu_item.html', {'item': item})
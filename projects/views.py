from django.http import HttpResponse


def home(request):
    return HttpResponse("""
    <h1>🧬 VacciFlow</h1>
    <h2>End-to-End Reverse Vaccinology 
Platform</h2>
    <hr>
    <p>Welcome to VacciFlow.</p>
    <p>Our mission is to automate vaccine candidate discovery.</p>
                            """)

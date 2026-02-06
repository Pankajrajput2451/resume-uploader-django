from django.shortcuts import render,redirect,get_object_or_404
from .forms import ResumeForm
from .models import Resume
from django.contrib import messages
from django.views import View 

class Homeview(View):
    def get(self,request):
        form=ResumeForm()
        candidate=Resume.objects.all()
        return render(request,'myapp/home.html',{"form":form,"candidates":candidate})
    def post(self, request):
        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Resume successfully submitted!')             
            return redirect('home')

        return render(request,'myapp/home.html', {'form': form,'candidates': Resume.objects.all()})
    
class CandidateDetailView(View):
    def get(self, request, id):
        candidate = get_object_or_404(Resume, id=id)

        return render(request, 'myapp/candidate_detail.html', {
            'candidate': candidate
        })

            
        
        
        


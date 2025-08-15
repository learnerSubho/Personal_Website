from django.shortcuts import render,redirect
from admin_corner import models
def portpholio(request):
    projects = models.Projects.objects.all()
    projects_thumbnail = []
    for project in projects:
        thumbnail_image = models.ProjectImage.objects.filter(project=project).first()
        image_url = thumbnail_image.image.url if thumbnail_image else None
        projects_thumbnail.append({'Project':project, 'thumbnail': image_url})
        
    context = {'Subhojit':models.frontImage.objects.last(),
               'Subhojit_desc':models.description.objects.first(),
               'Subhojit_cv':models.CV.objects.first(),
               'Subhojit_experience':models.Timeline_Details.objects.all(),
               'Subhojit_projects':models.Projects.objects.all(),
               'Subhojit_projects_thumbnail': projects_thumbnail,
               'Subhojit_blogs':models.Blog.objects.all(),
               }
    return render(request, 'portpholio.html',context)

def messages(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('msg')
        print(name, email, subject)
        models.Messages.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
    return redirect('portpholio')

def view_projects(request,id):
    projects = models.Projects.objects.get(id=id)
    context={
        'project': projects,
        'projects_photo': models.ProjectImage.objects.filter(project=projects),
    }
    return render(request,'view_project.html',context)
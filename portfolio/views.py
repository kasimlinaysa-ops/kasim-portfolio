from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm


HOBBIES = [
    {
        'number': '01',
        'title': 'Playing Online Games',
        'description': (
            'I enjoy playing online games because they are fun and entertaining. '
            'They also give me a chance to unwind and enjoy some free time.'
        ),
        'image': 'portfolio/images/hobby-gaming.jpg',
        'alt': 'Aesthetic minimalist gaming desk setup with soft warm lighting',
        'tag': 'Entertainment',
    },
    {
        'number': '02',
        'title': 'Singing',
        'description': (
            'Music is something I enjoy, and singing allows me to express myself, '
            'have fun, and enjoy my favorite songs.'
        ),
        'image': 'portfolio/images/hobby-singing.jpg',
        'alt': 'Studio microphone in soft natural light for singing',
        'tag': 'Music & Voice',
    },
    {
        'number': '03',
        'title': 'Dancing',
        'description': (
            'I enjoy dancing because it allows me to express myself through movement, '
            'enjoy music, and have fun.'
        ),
        'image': 'portfolio/images/hobby-dancing.jpg',
        'alt': 'Graceful dance movement in a softly lit studio',
        'tag': 'Movement',
    },
    {
        'number': '04',
        'title': 'Watching Movies and Sleeping',
        'description': (
            'I like watching movies because they entertain me and let me enjoy different stories. '
            'I also enjoy sleeping and resting whenever I have free time.'
        ),
        'image': 'portfolio/images/hobby-movies.jpg',
        'alt': 'Cozy sunlit bedroom corner for watching movies and resting',
        'tag': 'Rest & Cinema',
    },
    {
        'number': '05',
        'title': 'Reading Wattpad',
        'description': (
            'I enjoy reading stories on Wattpad because I like exploring different plots, '
            'characters, and ideas through reading.'
        ),
        'image': 'portfolio/images/hobby-wattpad.jpg',
        'alt': 'Quiet aesthetic reading setup with book and warm tea',
        'tag': 'Storytelling',
    },
]

DESIGN_TOOLS = [
    {
        'key': 'figma',
        'name': 'Figma',
        'role': 'UI & Layout Design',
        'summary': 'Wireframing, visual hierarchy, and soft editorial interface design.',
    },
    {
        'key': 'photoshop',
        'name': 'Photoshop',
        'role': 'Photo & Visual Editing',
        'summary': 'Color harmony, portrait retouching, and aesthetic visual composition.',
    },
    {
        'key': 'video_editing',
        'name': 'Video Editing',
        'role': 'Motion & Storytelling',
        'summary': 'Cutting clips, pacing audio, and crafting engaging visual stories.',
    },
]

DEV_TOOLS = [
    {
        'key': 'django',
        'name': 'Django',
        'role': 'Python Web Framework',
        'summary': 'Structured backend architecture, models, validation, and SQLite integration.',
    },
    {
        'key': 'javascript',
        'name': 'JavaScript',
        'role': 'Interactive Behavior',
        'summary': 'Smooth scroll reveals, active navigation states, and responsive interactions.',
    },
    {
        'key': 'html',
        'name': 'HTML',
        'role': 'Semantic Structure',
        'summary': 'Clean, accessible HTML5 markup for well-organized editorial sections.',
    },
    {
        'key': 'css',
        'name': 'CSS',
        'role': 'Editorial Styling',
        'summary': 'Responsive grids, refined typography, soft transitions, and visual polish.',
    },
]

PROJECT_POINTS = [
    {
        'index': '01',
        'title': 'Responsive Personal Portfolio',
        'detail': 'Build a fully responsive personal portfolio website for Linaysa P. Kasim.',
    },
    {
        'index': '02',
        'title': 'Curated Design Reference',
        'detail': 'Use the reference website as inspiration for its visual presentation, layout, animations, and interactive elements.',
    },
    {
        'index': '03',
        'title': 'Identity & Capabilities',
        'detail': 'Showcase personal information, interests, hobbies, design abilities, and development tools.',
    },
    {
        'index': '04',
        'title': 'Cohesive Digital Space',
        'detail': 'Create an elegant and user-friendly digital space that represents her personality and creativity.',
    },
]


def home(request):
    """Render Linaysa P. Kasim's personal portfolio and process contact messages."""
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            success_text = (
                f'Thank you, {contact_message.full_name}! '
                'Your message has been received and saved. Linaysa will get back to you soon.'
            )
            if is_ajax:
                return JsonResponse({'success': True, 'message': success_text})
            messages.success(request, success_text)
            return redirect(f"{reverse('portfolio:home')}#contact")

        if is_ajax:
            return JsonResponse(
                {
                    'success': False,
                    'message': 'Please review the highlighted fields and try again.',
                    'errors': form.errors,
                },
                status=400,
            )
        messages.error(request, 'Please review the highlighted fields below and try again.')
    else:
        form = ContactForm()

    context = {
        'form': form,
        'hobbies': HOBBIES,
        'design_tools': DESIGN_TOOLS,
        'dev_tools': DEV_TOOLS,
        'project_points': PROJECT_POINTS,
        'contact_info': {
            'name': 'Linaysa P. Kasim',
            'phone': '09267411662',
            'email': 'kasimlinaysa@gmail.com',
        },
    }
    return render(request, 'portfolio/home.html', context)

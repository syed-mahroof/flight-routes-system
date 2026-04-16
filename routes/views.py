from django.shortcuts import render, redirect
from .models import Airport
from .forms import AirportForm, SearchForm, ShortestPathForm
# Create your views here.


def add_airport(request):
    form = AirportForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_airport')

    return render(request, 'routes/add.html', {'form': form})


def find_path(request):
    form = SearchForm(request.POST or None)
    path = []
    total_distance = 0

    if form.is_valid():
        code = form.cleaned_data['code']
        try:
            node = Airport.objects.get(code=code)

            while node:
                path.append(node.code)
                total_distance += node.distance if node.parent else 0
                node = node.parent

            path.reverse()

        except Airport.DoesNotExist:
            path = ["Not Found"]

    return render(request, 'routes/path.html', {
        'form': form,
        'path': path,
        'distance': total_distance
    })



def get_total_distance(node):
    total = 0
    while node.parent:
        total += node.distance
        node = node.parent
    return total


def longest_path(request):
    airports = Airport.objects.all()
    max_distance = 0
    longest_node = None

    for airport in airports:
        # leaf node = no children
        if airport.children.count() == 0:
            dist = get_total_distance(airport)
            if dist > max_distance:
                max_distance = dist
                longest_node = airport

    return render(request, 'routes/longest.html', {
        'node': longest_node,
        'distance': max_distance
    })



def get_path_to_root(node):
    path = []
    while node:
        path.append(node)
        node = node.parent
    return path


def shortest_path(request):
    form = ShortestPathForm(request.POST or None)
    distance = None

    if form.is_valid():
        src_code = form.cleaned_data['source']
        dest_code = form.cleaned_data['destination']

        try:
            src = Airport.objects.get(code=src_code)
            dest = Airport.objects.get(code=dest_code)

            path1 = get_path_to_root(src)
            path2 = get_path_to_root(dest)

            # find LCA
            lca = None
            for n1 in path1:
                if n1 in path2:
                    lca = n1
                    break

            # distance = src → LCA + dest → LCA
            def dist_to(node, stop):
                d = 0
                while node != stop:
                    d += node.distance
                    node = node.parent
                return d

            distance = dist_to(src, lca) + dist_to(dest, lca)

        except Airport.DoesNotExist:
            distance = "Invalid Nodes"

    return render(request, 'routes/shortest.html', {
        'form': form,
        'distance': distance
    })
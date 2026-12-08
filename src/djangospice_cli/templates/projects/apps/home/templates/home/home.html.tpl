{% extends "base.html" %}

{% block title %}Home{% endblock %}

{% block content %}
<div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-semibold">
        Welcome {{user}}
    </h1>

    <p class="mt-2 text-gray-600">
        You're logged in
    </p>
</div>
{% endblock %}
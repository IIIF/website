---
title: "2027 Online Meeting"
layout: event
breadcrumbs:
  - label: All Events
    link: '{{ site.root_url }}/events/'
  - label: 2027 Online Meeting
    link: '{{ site.root_url }}/event/2027/online-meeting/'
hero:
  image: ""
  subtitle: Join us to learn the latest about IIIF and help shape the future of the community.
---

**The 2027 Online Meeting will take place January 26-28 and is free to attend.**

The Online Meeting is intended for a wide range of participants and interested parties, including digital image repository managers, content curators, software developers, scholars, and administrators at libraries, museums, cultural heritage institutions, software firms, and other organizations working with digital images and audio/visual materials.

As a counterpart to the IIIF in-person Annual Conference, this event is meant  both to introduce newcomers to IIIF and to provide a forum for discussion and dissemination for those with experience implementing and working with IIIF in a variety of contexts.

This event is guided by the [IIIF Code of Conduct](https://iiif.io/event/conduct).

## Registration

Registration is free through [Eventbrite](https://www.eventbrite.co.uk/e/2005919626601?aff=oddtdtcreator).


## Logistics

* This event is free and open to all attendees.
* Presentations will be recorded. 
* All sessions will be in English unless otherwise noted.
* The Call for Proposal and a link to register are forthcoming.

## Schedule

{% assign days = site.data.online_2027 | group_by: "Date" | sort: "name" %}
<p id="tz-note">All times are in US Eastern Time (EST).</p>
<nav id="toc" aria-label="Sessions">
  <ul>
  {% for day in days %}
    <li><a href="#{{ day.name }}">{{ day.name | date: "%A, %B %-d" }}</a>
      <ul>
      {% assign talks = day.items | sort: "Time" %}
      {% assign blocks = talks | group_by: "Block" %}
      {% for block in blocks %}
        <li><a href="#{{ day.name }}-{{ block.name | slugify }}">{% assign first = block.items.first %}<time class="local-time" datetime="{{ first.Date }}T{{ first.Time }}-05:00">{{ first.Time | date: "%-I:%M %p" }} EST</time> - {{ block.name | escape }}</a></li>
      {% endfor %}
      </ul>
    </li>
  {% endfor %}
  </ul>
</nav>
<br/>
<iframe id="gcal" src="https://calendar.google.com/calendar/embed?height=600&wkst=2&ctz=America%2FNew_York&dates=20270125/20270131&showPrint=0&mode=WEEK&showNav=0&title=IIIF%20Online%20Meeting%202027&showCalendars=0&src=c_65753ace5ecd5972edb348a800cbcb9ce64b640b8a6401fcbb5f2767d9aa275c%40group.calendar.google.com&color=%23c0ca33" style="border:solid 1px #777" width="800" height="600" frameborder="0" scrolling="no"></iframe>
<br/>

<div id="schedule">
{% for day in days %}
  <h2 id="{{ day.name }}">{{ day.name | date: "%A, %B %-d" }}</h2>
  <hr />
  {% assign talks = day.items | sort: "Time" %}
  {% assign blocks = talks | group_by: "Block" %}
  {% for block in blocks %}
    <h3 id="{{ day.name }}-{{ block.name | slugify }}">{{ block.name | escape }}</h3>
    {% for talk in block.items %}
      <h4><time class="local-time" datetime="{{ talk.Date }}T{{ talk.Time }}-05:00">{{ talk.Time | date: "%-I:%M %p" }} EST</time>{% if talk.Title != block.name %} - {{ talk.Title | escape }}{% endif %}</h4>
      {% if talk.Presenters and talk.Presenters != "" %}
        <p><i>{{ talk.Presenters | escape }}</i></p>
      {% endif %}
      {% if talk.Abstract and talk.Abstract != "" %}
        <details open >
          <summary>Abstract</summary>
          {{ talk.Abstract | markdownify }}
        </details>
        <a href="#toc">Back to Table of Contents</a>
        <br/><br/>
      {% endif %}
    {% endfor %}
  {% endfor %}
{% endfor %}
</div>

<script>
  // Times in online_2027.yml are EST (UTC-05:00); show them in the viewer's time zone.
  (function () {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    var dayKey = function (d, zone) {
      return d.toLocaleDateString('en-CA', { timeZone: zone }); // YYYY-MM-DD
    };
    document.querySelectorAll('time.local-time').forEach(function (el) {
      var when = new Date(el.getAttribute('datetime'));
      if (isNaN(when)) { return; }
      var text = when.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit', timeZoneName: 'short' });
      // Sessions are grouped under EST days, so flag times that fall on another local day
      if (dayKey(when, tz) !== dayKey(when, 'America/New_York')) {
        text = when.toLocaleDateString([], { weekday: 'short' }) + ' ' + text;
      }
      el.title = el.textContent;
      el.textContent = text;
    });
    var note = document.getElementById('tz-note');
    if (note) {
      note.textContent = 'Times are shown in your time zone (' + tz + '). Hover over a time to see it in US Eastern Time (EST).';
    }
    // Show the Google Calendar embed in the viewer's time zone too
    var cal = document.getElementById('gcal');
    if (cal && tz) {
      cal.src = cal.src.replace(/ctz=[^&]*/, 'ctz=' + encodeURIComponent(tz));
    }
  })();
</script>

Questions? Email us at <events@iiif.io>.

[iiif]: https://iiif.io/
[groups]: {{ site.url }}{{ site.baseurl }}/community/groups/
[consortium]: {{ site.url }}{{ site.baseurl }}/community/consortium/
[home-page]: http://iiif.io/
[iiif-discuss]: https://groups.google.com/forum/#!forum/iiif-discuss
[conduct]: {{ site.url }}{{ site.baseurl }}/event/conduct/
[hashtag]: https://twitter.com/search?q=%23iiif&src=typd
[twitter]: https://twitter.com/iiif_io
[cfp]: https://forms.gle/j1NJxV8vBuf76FPp7-->

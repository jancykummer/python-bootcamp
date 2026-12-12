from shlex import split
attendees = input("Enter all attendees: ")

# TODO: Print attendee names one at a time
attendees = attendees.split()


for attendee in attendees:
    print(attendee)
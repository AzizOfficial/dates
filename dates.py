"""
    File: dates.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program takes events
    and dates and creates a database that 
    is able to retrieve dates that have different 
    date formats.
"""


class Date:
    """
    Date represents date object, which stores a date in 
    canocial format and events for that date
    """
    def __init__(self, date, event):
        """
        This function is the initialization 
        of the class it stores date and event.

        Parameters: 
                date: the date in different formats
                event: the event that corressponds with the date

        """
        self._date = date_format(date)
        self._events = []   # list to store events
        self.add_event(event)   # add first event
        
    
    def add_event(self, event):
        """
        Adds an event to the list of events for the date
        
        Parameters:
                event : The event to add
                
        """
        # if event is not in list
        if event not in self._events:
            self._events.append(event)

    def __str__(self):
        """
        Returns a string representation of the Date object.
        
        Parameters: 
                None
        Returns:
            Concatinate: The formatted date and events
        """
        concatinate = ""
        for e in sorted(self._events):  # sort alphabetically
            concatinate += f"{self._date}: {e}\n"
        # remove whitespace
        concatinate = concatinate.strip() 
        return concatinate

class Dataset:
    """
    Dataset represents the dates as a Object, stored in a dict"""
    def __init__(self):
        """
        Initializes Dataset as an empty dict to store information
        
        Returns:
            None
        """
        self._dates_dict = {} 
    
    def add_date(self, event, date):
        """
        Adds events to corresponding dates. Checks if they exist
        or not as well.
        
        Parameters: 
                event: event (str)
                date: date (str)
        Returns:
            self._dates_dict
        """
        formatted_date = date_format(date)
        # if date is not in dict
        if formatted_date not in self._dates_dict:
            # Add new date and event
            self._dates_dict[formatted_date] = Date(formatted_date, event)
        else:
            # Add event to date
            self._dates_dict[formatted_date].add_event(event) 

    def retrieve(self, date):
        """
        Retrieves and prints all events with corresponding dates
        
        Parameters: 
            date: date (str)
        Returns:
            date: date in different formats
        """
        formatted_date = date_format(date)   # convert to canonical format
        if formatted_date in self._dates_dict:
            print(self._dates_dict[formatted_date])   # print all events

def date_format(date):
    """
        Converts different date formats into canonical format
        
        Parameters: 
                date (str): date in different format
        Returns:
            str: The formatted date 
        """
    months_dict = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, \
            "Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, \
            "Oct": 10, "Nov": 11, "Dec": 12}
    date = date.strip()

    # filters mm/dd/yyyy
    if "/" in date:
        list_date = date.split("/")
        yyyy = int(list_date[2])
        mm = int(list_date[0])
        dd = int(list_date[1])

    # filters yyyy-mm-dd
    elif "-" in date:
        list_date = date.split("-")
        yyyy = int(list_date[0])
        mm = int(list_date[1])
        dd = int(list_date[2])

    # filters name dd yyyy 
    else: 
        list_date = date.split()
        yyyy = int(list_date[2])
        mm = months_dict[list_date[0]]
        dd = int(list_date[1])
    
    return "{:d}-{:d}-{:d}".format(int(yyyy), int(mm), int(dd))


def main():
    """
        Main function reads a file and decides whether to insert new date
        or retrieve date based on the first letter of sentence then 
        prints output
        """
    filename = input()   # empty input

    data = Dataset()   # empty dataset 

    f = open(filename, 'r')   # read file
    for line in f:
        line = line.strip()
        if line[0] == "I":   # Insert
            f_colon = line.find(":")   # Find the first colon
            date = line[1:f_colon].strip()   # seperate date
            event = line[f_colon + 1:].strip()   # seperate event
            data.add_date(event, date) 
        elif line[0] == "R":   # Retrieve
            date = line[1:].strip()   # seperate date
            data.retrieve(date)
        else:
            print("Error - Illegal operation.")

main()
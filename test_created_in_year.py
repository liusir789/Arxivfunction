"""CSC108: Fall 2025 -- Assignment 3: arxiv.org metadata

Copyright and Usage Information
===============================

This code is provided solely for the personal and private use of students
taking CSC108 at the University of Toronto. Copying for purposes other than
this use is expressly prohibited. All forms of distribution of this code, 
whether as given or with any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2025 CSC108H1 Teaching Team
"""

import pytest
import arxiv_functions
from constants import (ID, TITLE, CREATED, MODIFIED, AUTHORS,
                       ABSTRACT, END, NameType, ArticleType, ArxivType)


# You can use this sample dictionary in your tests, if you choose
# You can also create your own sample dictionaries 
TEST_ARXIV = {
    '5090': {
        ID: '5090',
        TITLE: "Increasing Students' Engagement to Reminder Emails",
        CREATED: '',
        MODIFIED: '2022-08-02',
        AUTHORS: [('Yanez', 'Fernando'), ('Zavaleta-Bernuy', 'Angela')],
        ABSTRACT: 'Our metric of interest is open email rates.'},
    '03221': {
        ID: '03221',
        TITLE: 'Stargazer: An Interactive Camera Robot for How-To Videos',
        CREATED: '2023-03-01',
        MODIFIED: '2023-03-06',
        AUTHORS: [('Grossman', 'Tovi')],
        ABSTRACT: ('We present Stargazer, a novel approach for assisting ' +
                   'with tutorial content creation.')},
    '0001': {
        ID: '0001',
        TITLE: 'Cats and Dogs Can Co-Exist',
        CREATED: '2023-08-20',
        MODIFIED: '2023-10-02',
        AUTHORS: [('Smith', 'Jacqueline E.'), ('Sharmin', 'Sadia')],
        ABSTRACT: 'We show a formal proof that cats and dogs\n' +
        'can peacefully co-exist!'},
    '108': {
        ID: '108',
        TITLE: 'CSC108 is the Best Course Ever',
        CREATED: '2023-09-01',
        MODIFIED: '',
        AUTHORS: [('Smith', 'Jacqueline E.'), ('Zavaleta-Bernuy', 'Angela'), 
                  ('Campbell', 'Jen')],
        ABSTRACT: 'We present clear evidence that Introduction to\n' + \
        'Computer Programming is the best course'},    
    '42': {
        ID: '42',
        TITLE: '',
        CREATED: '2023-05-04',
        MODIFIED: '2023-05-05',
        AUTHORS: [],
        ABSTRACT: 'This is a strange article with no title\n' + \
        'and no authors.\n\nIt also has a blank line in its abstract!'}
}



def test_article_year_match() -> None:
    """Test created_in_year with an article that was created in the given year.
    """
    actual = arxiv_functions.created_in_year(TEST_ARXIV, '108', 2023)
    expected = True
    assert actual == expected
    

# TODO: Write the rest of your test cases for created_in_year here. 
# We have provided one for you to use an example. 
    
def test_article_year_mismatch() -> None:
    """Test created_in_year with an exists article, but the created year does
    not match the given year.
    """
    actual = arxiv_functions.created_in_year(TEST_ARXIV, '108', 2022)
    expected = False
    assert actual == expected
    
def test_article_not_found() -> None:
    """Test created_in_year with Ariticle ID does not occur in the dictionary.
    """
    actual = arxiv_functions.created_in_year(TEST_ARXIV, '9999', 2023)
    expected = False
    assert actual == expected
    
def test_article_missing_created_date() -> None:
    """Test created_in_year with an article that has an empty created date.
    """
    actual = arxiv_functions.created_in_year(TEST_ARXIV, '5090', 2022)
    expected = False
    assert actual == expected
    
def test_article_empty_dict() -> None:
    """Test created_in_year with an empty dictionary.
    """
    actual = arxiv_functions.created_in_year({}, '108', 2023)
    expected = False
    assert actual == expected
    
if __name__ == '__main__':
    pytest.main(['test_created_in_year.py'])

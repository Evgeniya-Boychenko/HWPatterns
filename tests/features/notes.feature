Feature: Note API
  Scenario: Creating a new note with valid title and content
    Given I have valid data
    When I send the request for creating a new note
    Then The response status code should be 200

  Scenario: Creating a new note with wrong title and content
    Given I have wrong data
    When I send the request for creating a new note
    Then The response status code should be 422

  Scenario: Getting the note list without notes
    Given I don't have a note list
    When I send the request for getting the note list
    Then The response status code should be 200

  Scenario: Getting the note list with notes
    Given I have a note list
    When I send the request for getting the note list
    Then The response status code should be 200

  Scenario: Getting the note by the valid id
    Given I have a valid id
    When I send the request for getting the note
    Then The response status code should be 200

  Scenario: Getting the note by the wrong id
    Given I have a wrong id
    When I send the request for getting the note
    Then The response status code should be 404

  Scenario: Editing the note by the valid id
    Given I have a valid id
    When I send the request for editing the note
    Then The response status code should be 200

  Scenario: Editing the note by the wrong id
    Given I have a wrong id
    When I send the request for editing the note
    Then The response status code should be 404

  Scenario: Deleting the note by the valid id
    Given I have a valid id
    When I send the request for deleting the note
    Then The response status code should be 200

  Scenario: Deleting the note by the wrong id
    Given I have a wrong id
    When I send the request for deleting the note
    Then The response status code should be 404






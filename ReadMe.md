# About

Look into each folder for more info.  General summary:
* server - the backend server
* frontend - the react frontend server
* flyway - sql schema defintion
* data - the data import script

# Notes to Interviewers
There is still room for improvement for the code, for interview purposes, some shortcuts were made.  
Here is the list of things I would do if this was more production code

* Add unit test, the server code already design to accept mocking by breaking logic into components.  Candidate for mocking is the repository
* We should enum the state and gender fields
* We should store the first and last name all in uppercase.  This way the sql query doest have to use LIKE to find by name ignoring case.  Also allow us to index the columns for faster look up.  There is no index on first and last name because we use the LIKE query right now. 
* The sql generation right now use hard coded table names.  This should be extracted into some sort of config or const def instead.  Also consider looking into ORM for larger projects 
* There are few hard coded values like server url that should not be hard coded.  
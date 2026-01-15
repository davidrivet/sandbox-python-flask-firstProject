# inspired from
Flask pour Python: Introduction en 10min au framework web
https://youtu.be/rGn9XvODhOs

# installation of virtualenv needed via commnand
pip3 install virtualenv

# create virtual environment
virtualenv -p python3 .venv
# or if you get an error on previous command saying something like
# ... "This environment is externally managed" ...
python3 -m venv .venv

# activate new virtual environment
source .venv/bin/activate

# install Flask in the current virtual environment
pip install Flask

# run flask app
flask run === flask --app app run

# if you prefer to have everything running in a docker container...
# first build the container
docker build -t my-app .
# then run it
docker run -d -p 5001:5001 --name my-app-test my-app
# then browse to http://localhost:5001/ etc

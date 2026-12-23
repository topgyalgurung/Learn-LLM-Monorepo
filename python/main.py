import requests


def call_random_user():
    base_url="https://randomuser.me/api"

    try:
            response = requests.get(base_url, timeout=10)
            response.raise_for_status()
    
            # data = response.json()
            # print(data)
            # print(response.text)
            # print("content: ",response.content) # b' -> raw bytes

            data = response.json()["results"][0]["gender"]
            print(data)

            # query parameter
            response = requests.get(f"{base_url}?gender=female").json()
            print(response)

            # params - to avoid rebuild url over again 
            query_params = {"gender":"female"}
            requests.get(f"{base_url}", params=query_params).json()
            
                                   
    except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err} (Status code: {response.status_code})")


def cat_api():
      response = requests.get("https://api.thecatapi.com/v1/breeds")
      print("response:", response)
      print("Status Code: ", response.status_code)
      print(response.reason)
    #   print(response.text)
      print("Response Headers: ", response.headers)
    #   print(response.request)

      request = response.request
      print("url: ",request.url)
      print("path url: ", request.path_url)
      print("method: ", request.method)
      print("Request Headers: ", request.headers)
            

def image_chart_api():
    url="https://image-charts.com/chart?chs=700x125&cht=ls&chd=t:23,15,28"
    try:
        response = requests.get(url)
        content_type = response.headers.get("Content-Type")
        print(content_type)

        # store in a file 
        with open("chart.png", mode="wb") as file:
             file.write(response.content)

    except requests.exceptions.HTTPError as http_err:
         print(f"HTTP error occurred: {http_err} (Status code: {response.status_code})")

def call_authenticated_nasa_api():
     endpoint = "https://api.nasa.gov/mars-photos/api/v1/rovers/curiosity/photos"
     api_key="DEMO_KEY"
     query_params={"api_key":api_key, "earth_date": "2020-07-01"}
     response = requests.get(endpoint, params=query_params)
     response.json()
     response.json()["photos"]


def call_oauth_github_api():
     # REPLACE the following variables with your Client ID and Client Secret
    CLIENT_ID = "<REPLACE_WITH_CLIENT_ID>"
    CLIENT_SECRET = "<REPLACE_WITH_CLIENT_SECRET>"

    # REPLACE the following variable with what you added in the
    # "Authorization callback URL" field
    REDIRECT_URI = "<REPLACE_WITH_REDIRECT_URI>"

    params = {
         "client_id": CLIENT_ID,
         "redirect_uri": REDIRECT_URI,
         "scope":"user",
         "response_type":"code",
    }

    endpoint="https://github.com/login/oauth/authorize"
    response = requests.get(endpoint, params=params)
    return response.url


if __name__=="__main__":
    call_random_user()
    # cat_api()
    # image_chart_api()
    call_authenticated_nasa_api()
    call_oauth_github_api()


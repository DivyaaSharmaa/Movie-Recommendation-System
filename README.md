Project Description:
The Movie Recommendation System is a Python-based application that helps users discover movies similar to their favorites. Leveraging data from The Movie Database (TMDb) API, this system analyzes movie genres to provide intelligent suggestions, enhancing the movie-watching experience.
The system works by fetching popular movies from TMDb and converting their genres into numerical representations using TF-IDF (Term Frequency–Inverse Document Frequency). It then calculates cosine similarity between movies to identify which ones share similar genres. Users can input the name of a movie through a graphical interface built with Tkinter, and the system returns a list of recommended movies.
This project demonstrates the practical application of natural language processing (NLP) techniques and machine learning algorithms in building recommendation engines. It also provides a hands-on example of integrating APIs and creating interactive GUIs for end users.

Key Features:
-Fetches real-time popular movie data using TMDb API.
-Recommends movies based on genre similarity using TF-IDF and cosine similarity.
-Simple and user-friendly GUI built with Tkinter.
-Handles invalid input and provides clear messages to users.
-Can be extended to include movie posters, ratings, or other metadata for enhanced recommendations.

Technologies Used:
-Python – programming language
-Pandas – for data handling
-Scikit-learn – TF-IDF vectorization and similarity calculations
-Tkinter – GUI development
-TMDb API – fetching movie data

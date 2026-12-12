# Import local package
import text_analyzer

datacamp_tweets = "daasd dsadga sdg a"


def plot_count():
    # Sum word_counts using sum_counters from text_analyzer
        word_count_totals = text_analyzer.sum_counters(word_counts)
    
    # Plot word_count_totals using plot_counter from text_analyzer
    text_analyzer.plot_counter(word_count_totals)

def print_text_attr():
    # Create an instance of Document with datacamp_tweet
    my_document = text_analyzer.Document(text=datacamp_tweets)

    # Print the text attribute of the Document instance
    print(my_document.text)


def social_media_analyze():
    # Social Media, using child class  

    # Create a SocialMedia instance with datacamp_tweets
    dc_tweets = text_analyzer.SocialMedia(text=datacamp_tweets)

    # Print the top five most mentioned users
    print(dc_tweets.mention_counts.most_common(5))

    # Plot the most used hashtags
    text_analyzer.plot_counter(dc_tweets.hashtag_counts,n_most_common=1)

def dir_and_help():
    """exploring dir and help"""

    # Create instance of document
    my_doc = text_analyzer.Document(datacamp_tweets)

    # identify my_doc methods and attributes 
    dir(my_doc) # found new plot method - plot_counts()

    # see how to properly use new functionality
    help(my_doc.plot_counts)

    # Plot the word_counts of my_doc
    my_doc.plot_counts()  


def use_inherited_method():
     # Create instance of Tweets
    my_tweets = text_analyzer.Tweets(text=datacamp_tweets)

    help(my_tweets.plot_counts)

    # Plot the most used hashtags in the tweets
    my_tweets.plot_counts('hashtag_counts')

    #Use the plot_counts() method of the retweets attribute to plot the most used hashtag_counts in the retweets subset of the data.
    # Plot the most used hashtags in the retweets
    my_tweets.retweets.plot_counts("hashtag_counts")

     
def main():

    plot_count()
    print_text_attr()
    social_media_analyze()
    dir_and_help()
    use_inherited_method()



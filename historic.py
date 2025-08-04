import connection
import lookup
import pandas as pd
import datetime as dt
from time import sleep

def hist_data(ticker, st_date, end_date, candelsticks_interval, exchange="NSE"):
    # candle data request
    params={
         "exchange": exchange,
         "symboltoken": lookup.token_lookup(ticker, lookup.instrument_list),
         "interval": candelsticks_interval,
         "fromdate": st_date,
         "todate": end_date
    }
    hist_data = connection.smartApi.getCandleData(params)
    df_hist_data = pd.DataFrame(hist_data["data"], columns=["date","open","high","low","close","volume"])
    df_hist_data.set_index("date", inplace=True)
    return df_hist_data

def hist_data_from_today(ticker, duration, interval, exchange="NSE"):
    params={
         "exchange": exchange,
         "symboltoken": lookup.token_lookup(ticker, lookup.instrument_list),
         "interval": interval,
         "fromdate": (dt.date.today() - dt.timedelta(duration)).strftime("%Y-%m-%d %H:%M"),
         "todate": dt.date.today().strftime("%Y-%m-%d %H:%M")
    }
    hist_data = connection.smartApi.getCandleData(params)
    df_hist_data = pd.DataFrame(hist_data["data"], columns=["date","open","high","low","close","volume"])
    df_hist_data.set_index("date", inplace=True)
    df_hist_data.index = pd.to_datetime(df_hist_data.index)
    df_hist_data.index = df_hist_data.index.tz_localize(None)
    return df_hist_data

hist_data("HDFC", "2025-07-25 11:15", "2025-08-03 12:00", "ONE_DAY")
hist_data_from_today("HDFC", 1000, "ONE_HOUR")

# There is a limit in the list of Max no of days upto which data can be provided. 
# Most APIs restrict the amount of data you can fetch in a single request (e.g., up to 100 or 1000 days). 
# A dedicated function is needed to bypass this limit by fetching the data in smaller chunks and stitching them together.
# This is needed for Backtesting Trading Strategies: We need several years of data to test how a strategy would have performed through different market conditions.

'''
# Fetches historical data for a long duration by making multiple API calls.
def get_extended_hist_data_2(ticker, duration_days, interval, exchange="NSE"):
    to_date = dt.datetime.now()
    from_date = to_date - dt.timedelta(days=duration_days)
    
    all_data_chunks = [] # Use a list to store chunks for better performance

    while from_date < to_date:
        # Define the end date for the current chunk (max 100 days from start)
        chunk_end_date = from_date + dt.timedelta(days=99)
        
        params = {
            "exchange": exchange,
            "symboltoken": lookup.token_lookup(ticker, lookup.instrument_list),
            "interval": interval,
            "fromdate": from_date.strftime('%Y-%m-%d %H:%M'),
            "todate": chunk_end_date.strftime('%Y-%m-%d %H:%M')
        }

        hist_data_chunk = connection.smartApi.getCandleData(params)
        temp = pd.DataFrame(hist_data_chunk["data"], columns=["date", "open", "high", "low", "close", "volume"])
        all_data_chunks.append(temp)
        
        # Set the start date for the next loop
        from_date += dt.timedelta(days=100)
        
        # Add a small delay to respect API rate limits
        sleep(0.4)

    # Concatenate all chunks at once (much faster)
    df_data = pd.concat(all_data_chunks, ignore_index=True)
    
    # 7. Process the final DataFrame
    df_data.set_index("date", inplace=True)
    df_data.index = pd.to_datetime(df_data.index).tz_localize(None)
    df_data.sort_index(inplace=True)
    df_data.drop_duplicates(inplace=True) # Remove any overlapping data points
    
    return df_data

def get_extended_hist_data(ticker, duration_days, interval, exchange="NSE"):
    end_date = dt.datetime.now()
    st_date = end_date - dt.timedelta(duration_days)
    st_date = dt.datetime(st_date.year, st_date.month, st_date.day, 9, 15)
    end_date = dt.datetime(end_date.year, end_date.month, end_date.day)

    df_data = pd.DataFrame(columns=["date", "open", "high", "low", "close", "volume"])

    while st_date < end_date:
        sleep(0.4)
        params = {
            "exchange": exchange,
            "symboltoken": lookup.token_lookup(ticker, lookup.instrument_list),
            "interval": interval,
            "fromdate": st_date.strftime('%Y-%m-%d %H:%M'),
            "todate": end_date.strftime('%Y-%m-%d %H:%M')
        }
        
        hist_chunk = connection.smartApi.getCandleData(params)
        temp = pd.DataFrame(hist_chunk["data"], columns=["date", "open", "high", "low", "close", "volume"])
        df_data = temp.append(df_data, ignore_index=True)
        end_date = dt.datetime.strptime(temp["date"].iloc[0][:16], "%Y-%m-%dT%H:%M")

    df_data.set_index("date", inplace=True)
    df_data.index = pd.to_datetime(df_data.index).tz_localize(None)
    return df_data

final_data = hist_data_extended("HDFC", 120, "ONE_HOUR", lookup.instrument_list)
print(final_data)

# Get 3 years of daily data for HDFC
# hdfc_3y_data = get_extended_hist_data("HDFC", 3 * 365, "ONE_DAY")

# Get 500 days of hourly data for RELIANCE
# reliance_hourly_data = get_extended_hist_data("RELIANCE", 500, "ONE_HOUR")

'''


# for multi tickers, we can use dictionary data structure
tickers = ["HDFC", "HCLTECH", "INFY"]

def hist_data_with_multi_tickers(ticker, duration, interval, exchange="NSE"):
    hist_data_tickers = {}
    for ticker in tickers:
        params={
             "exchange": exchange,
             "symboltoken": lookup.token_lookup(ticker, lookup.instrument_list),
             "interval": interval,
             "fromdate": (dt.date.today() - dt.timedelta(duration)).strftime("%Y-%m-%d %H:%M"),
             "todate": dt.date.today().strftime("%Y-%m-%d %H:%M")
        }
        hist_data = connection.smartApi.getCandleData(params)
        df_hist_data = pd.DataFrame(hist_data["data"], columns=["date","open","high","low","close","volume"])
        df_hist_data.set_index("date", inplace=True)
        df_hist_data.index = pd.to_datetime(df_hist_data.index)
        df_hist_data.index = df_hist_data.index.tz_localize(None)
        hist_data_tickers[ticker] = df_hist_data
    return hist_data_tickers

tickers_data = hist_data_with_multi_tickers(tickers, 120, "ONE_HOUR")


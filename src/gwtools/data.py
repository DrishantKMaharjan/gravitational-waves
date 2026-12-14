''' This fetches the strain data from GWOSC. '''

from pathlib import Path
from gwosc.datasets import event_gps  
from gwpy.timeseries import TimeSeries

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

def load_strain(event, detector="H1", before=16, after=16):

    '''
    This function returns the strain data of an event. for example, load_strain("GW150914","L1")
    The detector can be  "H1, V1, L1, G1" referring to Hanford, Virgo, Livingston and Geo600 respectively.
    This ofcourse depends on whether the detector was used for the event to begin with, For example, GW150914 was only detected by H1 and L1, trying to fetch data for that event using G1 will simply throw an error.

    `before` and `after` just takes the time series (in seconds) before and after the event time.
    '''
    
    gps = event_gps(event)
    DATA_DIR.mkdir(exist_ok=True)

    #The data file will look like "GW150914_L1_16_16.hdf5" This is helpful to tell which event, detecter and time window was used.
    path = DATA_DIR / f"{event}_{detector}_{before}_{after}.hdf5" 

    #Caching the data so that if it;s already downloaded, it just reads the saved file.
    if path.exists():
        return TimeSeries.read(path)

    #If the data file doesnt exist, it fetches the strain from GWOSC.

    strain = TimeSeries.fetch_open_data(detector, gps - before, gps + after)
    strain.write(path)
    return strain

#This returns a gwpy timeseries of the strain data.
from core.validation import validate_data
def test_invalid_destination():
    p=[dict(parcel_id='p',destination_id='bad',weight=1,volume=1)]
    l=[dict(location_id='D',latitude=0,longitude=0)]
    assert validate_data(p,l)

from algorithms.sorting import merge_sort, insertion_sort
def test_sorts():
    data=[3,1,2,1]
    assert merge_sort(data,key=lambda x:x)==[1,1,2,3]
    assert insertion_sort(data,key=lambda x:x)==[1,1,2,3]

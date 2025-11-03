from os import environ
    
def split_bucket_env() ->(str, str):
    """Basic function to extract the name of the bucket
    and the folder structure behind it. As several Google
    Storage libraries need to know just the name of the 
    bucket, it's needed to make this division. This 
    function returns a tuple in which the first element
    is the bucket name and the second one is a fixed
    path inside the bucket.

    :return: Bucket name, bucket path prefix
    :rtype: (str, str)
    """
    bucket_info = environ.get('BUCKET', '')
    
    if '/' in bucket_info:
        parts = bucket_info.split('/', 1)
        bucket_name = parts[0]
        bucket_path = parts[1]
    else:
        bucket_name = bucket_info
        bucket_path = ''
    
    return bucket_name, bucket_path
        
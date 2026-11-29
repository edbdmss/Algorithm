select COUNT(ID) as FISH_COUNT, max(length) as MAX_LENGTH, FISH_TYPE
from FISH_INFO
group by FISH_TYPE
having AVG(LENGTH) >= 33;
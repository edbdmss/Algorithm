select COUNT(F.ID) as FISH_COUNT, max(F.length) as MAX_LENGTH, F.FISH_TYPE
from 
(select ID, FISH_TYPE, case when LENGTH < 10 then 10 
                            when LENGTH is null then 10
                            else LENGTH
                            end as LENGTH, TIME
from FISH_INFO
) F
group by F.FISH_TYPE
having AVG(F.LENGTH) >= 33
order by F.FISH_TYPE;
select distinct(E.ID), count(D.PARENT_ID) as CHILD_COUNT
from ECOLI_DATA E
left outer join 
(select ID, PARENT_ID
from ECOLI_DATA) D
on E.ID = D.PARENT_ID
group by E.ID;
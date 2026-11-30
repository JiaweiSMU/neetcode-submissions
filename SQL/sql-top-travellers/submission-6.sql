-- Write your query below
select name, coalesce(sum(distance),0) as travelled_distance 
from users as u left join rides as r
on u.id = r.user_id
group by name
order by travelled_distance DESC, name ASC

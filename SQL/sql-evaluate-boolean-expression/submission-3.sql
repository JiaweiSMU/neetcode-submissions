-- Write your query below
select left_operand, operator, right_operand,
    case
        when operator = '>' and v.value > v1.value then 'true'
        when operator = '<' and v.value < v1.value then 'true'
        when operator = '=' and v.value = v1.value then 'true'
        else 'false'
    end as value
    from expressions as e
    join variables as v
    on e.left_operand = v.name
    join variables as v1
    on e.right_operand = v1.name

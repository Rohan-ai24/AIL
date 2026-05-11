jobs = []

n = int(input("Enter number of jobs: "))

for i in range(n):

    job_id = input("Enter job id: ")

    deadline = int(input("Enter deadline: "))

    profit = int(input("Enter profit: "))

    jobs.append((profit, deadline, job_id))


jobs.sort(reverse=True)

max_deadline = max(job[1] for job in jobs)

slots = [None] * max_deadline

total_profit = 0


for profit, deadline, job_id in jobs:

    for j in range(deadline - 1, -1, -1):

        if slots[j] is None:

            slots[j] = job_id

            total_profit += profit

            break


print("Selected Jobs:")

for job in slots:

    if job is not None:

        print(job)

print("Total Profit =", total_profit)
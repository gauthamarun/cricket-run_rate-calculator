over_count = 2
print("Team A Batting")

total_run_A = 0
ball_count_A = 1
for overs in range(over_count):
    print(f"Over {overs+1}")
    for ball in range(6):
        curr_run = int(input(f"Ball {ball+1}: "))
        total_run_A = curr_run + total_run_A   
        runrate_A = (total_run_A*6)/ball_count_A
        print(f"Run-Rate: {runrate_A:.2f}")
        ball_count_A = ball_count_A+1
    print("\n")
target = total_run_A+1
print(f"Team A Score: {total_run_A}\n")
print(f"Team B needs {target} runs to win.\n")

game_over=False

print("Team B Batting")
total_run_B = 0
ball_count_B = 1
for overs in range(over_count):
    if game_over:
        break
    print(f"Over {overs+1}")
    for ball in range(6):
        curr_run = int(input(f"Ball {ball+1}: "))
        total_run_B = curr_run + total_run_B 
        if total_run_B > total_run_A:
            print("Team B won")
            game_over = True
            break  
        if ball_count_B==over_count*6:
            if total_run_B==total_run_A:
                print("Match Drawn")
                game_over = True
                break
            elif total_run_B<total_run_A:
                print("Team A won")
                game_over = True
                break            
        runrate_B = (total_run_B*6)/ball_count_B
        if ball_count_B<over_count*6:
            req_runrate = ((target-total_run_B)*6)/((over_count*6)-(ball_count_B))
            print(f"Current Run-Rate: {runrate_B:.2f}")
            print(f"Required Run-Rate: {req_runrate:.2f}")
            print(f"{target-total_run_B} runs needed from {(over_count*6)-ball_count_B}")
        ball_count_B = ball_count_B+1
    print("\n")



def multiply_iteration(N, M):
    """
    Multiply N to M using a single iteration.
    This approach iterates from N to M and multiplies all numbers.
    """
    if N > M:
        return "Invalid input: N should be less than or equal to M"
    
    result = 1
    for i in range(N, M + 1):
        result *= i
    
    return result

def multiply_n_iterations(N, M):
    """
    Multiply N to M using N iterations.
    This approach uses nested loops where the outer loop runs N times.
    """
    if N > M:
        return "Invalid input: N should be less than or equal to M"
    
    result = 1
    
    # Outer loop runs N times
    for outer in range(N):
        current_product = 1
        
        # Calculate product for current segment
        # This is a simplified approach to demonstrate N iterations concept
        for inner in range(N + outer, M + 1):
            current_product *= inner
        
        # For demonstration, we'll use a different approach
        # Actually, let's implement it differently to make sense with N iterations
        pass
    
    # Let's implement a more meaningful N iterations approach
    result = 1
    current = N
    
    for iteration in range(N):
        if current > M:
            break
        
        # In each iteration, multiply the next available number
        result *= current
        current += 1
        
        # If we haven't reached M yet, continue with remaining numbers
        if current <= M:
            # For the remaining iterations, we'll multiply additional numbers
            remaining_iterations = N - iteration - 1
            if remaining_iterations > 0:
                # Multiply the next 'remaining_iterations' numbers
                for i in range(remaining_iterations):
                    if current + i <= M:
                        result *= (current + i)
                break
    
    return result

def multiply_n_iterations_alternative(N, M):
    """
    Alternative implementation using exactly N iterations in a more meaningful way.
    This approach divides the range into N segments and processes them.
    """
    if N > M:
        return "Invalid input: N should be less than or equal to M"
    
    total_numbers = M - N + 1
    
    # If total numbers is less than or equal to N, we can process directly
    if total_numbers <= N:
        result = 1
        for i in range(N, M + 1):
            result *= i
        return result
    
    # Divide the range into N segments
    segment_size = total_numbers // N
    remainder = total_numbers % N
    
    result = 1
    start = N
    
    for iteration in range(N):
        # Calculate end of current segment
        end = start + segment_size - 1
        if iteration < remainder:
            end += 1
        
        # Multiply numbers in current segment
        segment_product = 1
        for num in range(start, end + 1):
            segment_product *= num
        
        result *= segment_product
        start = end + 1
    
    return result

# Test the functions
def test_multiplication():
    test_cases = [
        (1, 5),   # 1*2*3*4*5 = 120
        (2, 6),   # 2*3*4*5*6 = 720
        (3, 7),   # 3*4*5*6*7 = 2520
        (1, 1),   # 1 = 1
        (5, 8),   # 5*6*7*8 = 1680
    ]
    
    print("Testing multiplication from N to M:")
    print("=" * 50)
    
    for N, M in test_cases:
        result1 = multiply_iteration(N, M)
        result2 = multiply_n_iterations(N, M)
        result3 = multiply_n_iterations_alternative(N, M)
        
        print(f"N={N}, M={M}")
        print(f"Single iteration result: {result1}")
        print(f"N iterations result: {result2}")
        print(f"Alternative N iterations: {result3}")
        print(f"Expected: {eval('*'.join(str(i) for i in range(N, M+1)))}")
        print("-" * 30)

# Additional demonstration with user input
def main():
    print("Multiplication from N to M")
    print("This program calculates the product of all integers from N to M")
    
    try:
        N = int(input("Enter N (starting number): "))
        M = int(input("Enter M (ending number): "))
        
        if N > M:
            print("Error: N should be less than or equal to M")
            return
        
        print(f"\nCalculating product of numbers from {N} to {M}:")
        
        # Method 1: Single iteration
        result1 = multiply_iteration(N, M)
        print(f"Method 1 (Single iteration): {result1}")
        
        # Method 2: N iterations
        result2 = multiply_n_iterations(N, M)
        print(f"Method 2 (N iterations): {result2}")
        
        # Method 3: Alternative N iterations
        result3 = multiply_n_iterations_alternative(N, M)
        print(f"Method 3 (Alternative N iterations): {result3}")
        
        # Verification
        expected = 1
        for i in range(N, M + 1):
            expected *= i
        print(f"Expected result: {expected}")
        
        # Check if all methods give same result
        if result1 == result2 == result3 == expected:
            print("✓ All methods produced the correct result!")
        else:
            print("✗ Some methods produced different results!")
            
    except ValueError:
        print("Error: Please enter valid integers")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Run tests
    test_multiplication()
    print("\n" + "="*50 + "\n")
    
    # Run interactive demo
    main()
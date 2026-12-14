import java.util.Scanner;

public class Main{
	public static void main(String[] args){
	Scanner sc = new Scanner(System.in);
	int a = sc.nextInt(), b = sc.nextInt() , c = sc.nextInt() , d = sc.nextInt();
	int e = sc.nextInt(), f = sc.nextInt() , g = sc.nextInt() , h = sc.nextInt();
	
	int x = a+b+c+d;
	int y = e+f+g+h;
	System.out.println(Math.max(x,y));
	}
}
	
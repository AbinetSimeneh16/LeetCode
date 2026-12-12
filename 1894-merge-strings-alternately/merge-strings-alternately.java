import java.util.Scanner;
class Solution {
    public String mergeAlternately(String word1, String word2) {
        int x=word1.length();
        int y=word2.length();
        int left=0;
        int n=0;
        String merged="";
        if (x>y)
        {
            left=x-y;
            char[]a=new char[left];
            for(int i=y;i<x;i++)
            {
                a[n]=word1.charAt(i);
                n+=1;

            }
            for(int j=0;j<y;j++)
            {
                merged=merged+word1.charAt(j)+word2.charAt(j);
            }
            for(int z=0;z<n;z++)
            {
                merged=merged+a[z];
            }
            return merged;
            
            
        }
        else if(y>x){
            left=y-x;
            char[]a=new char[left];
            for(int i=x;i<y;i++)
            {
                a[n]=word2.charAt(i);
                n+=1;

            }
            for(int j=0;j<x;j++)
            {
                merged=merged+word1.charAt(j)+word2.charAt(j);
            }
            for(int z=0;z<n;z++)
            {
                merged=merged+a[z];
            }
            return merged;
        }
        else
        {
            for(int j=0;j<x;j++)
            {
                merged=merged+word1.charAt(j)+word2.charAt(j);
            }
            return merged;
        }

        
        
        
    }
}
public class Main{
    public static void main(String Args[])
    {
        Scanner scanner=new Scanner(System.in);
        System.out.println("Enter the first word");
        String word1=scanner.nextLine();
        System.out.println("Enter the second word");
        String word2=scanner.nextLine();
        Solution solution=new Solution();
        System.out.println(solution.mergeAlternately(word1,word2));
    }
}
package dev.iker.game;

import java.util.Arrays;
import java.util.Scanner;

public class Main {

	public static void main(String[] args) {
		
		Start();
							
//						switch (choice5) {
//						
//						case 1:
//							System.out.println("The creature notices you \"intimidating\" it");
//							System.out.println("Visibly annoyed, it kills you");
//							System.out.println("That's what it thinks, because you're actually alive");
//							System.out.println("In reality, you just faint and you wake up in a place you've never seen before");
//							System.out.println("It's not particularly strange; you just haven't seen it before");
//							System.out.println("What do you do? \n");
//							System.out.println("Bad ending 2: The loop \n");
//							System.out.println("Recompile the code to play again");
//							
//							break;
//							
//						case 2:
//							
//							System.out.println("You leave");
//							System.out.println("What do you do now?");
//							System.out.println("[1: Run into a wall, 2: Give up and try to live here]");
//							int choice6 = scanner.nextInt();
//							
//							switch (choice6) {
//							
//							case 1:
//								
//								System.out.println("You run into a wall");
//								System.out.println("It isn't solid");
//								System.out.println("You escape the city and wake up in your bed");
//								System.out.println("Was it a dream? \n");
//								System.out.println("\"He managed to escape\"");
//								System.out.println("\"Impressive\"");
//								System.out.println("\"Not many would risk their life by running into a wall for no reason, after all\"");
//								System.out.println("\"I'll let him free\"");
//								System.out.println("\"For now...\" \n");
//								System.out.println("Doesn't-matter ending: \"Let's just forget that, shall we?\" \n");
//								System.out.println("Recompile the code to play again");
//								
//								break;
//							
//							case 2:
//
//								System.out.println("You give up");
//								System.out.println("He isn't happy");
//								System.out.println("You were very close to escape yet you gave up");
//								System.out.println("He'd rather kill you than watching you not being entertaining for him");
//								System.out.println("He teleports behind you and whispers into your ear: \"We do a little bit of trolling\"");
//								System.out.println("Then, he kills you \n");
//								System.out.println("Bad ending 3: Too boring \n");
//								System.out.println("Recompile the code to play again");
//								
//								break;
//							}
//							
//							break;
//							
//						}
//						
//						break;
//						
//					}
//					
//					break;
//					
//				case 2:
//					
//					System.out.println("2");
//					
//					break;
//					
//				}
//				
//				break;
//				
//			
//			break;
//		
	}
	
	public static void Start() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("You wake up in a place you've never seen before");
		System.out.println("It's not particularly strange; you just haven't seen it before");
		System.out.println("What do you do?");
		System.out.println("[1: Explore, 2: Wait for something to happen]");
		int choice1 = scanner.nextInt();
		switch (choice1) {
		
		case 1:
			
			Choice1_1();
			
			break;
			
		case 2:
			
			System.out.println(2);
			
			break;
		}
		
	}
	
	
	
	public static void Choice1_1() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("You start exploring");
		System.out.println("The place is a city and it seems to be abandoned");
		System.out.println("You find something on the floor");
		System.out.println("Do you want to check what it is?");
		System.out.println("[1: Check it, 2: Keep exploring]");
		int choice2 = scanner.nextInt();
		
		switch (choice2) {
		
		case 1:
			
			Choice2_1();
			
			break;
			
		case 2:
			
			
			
			break;
		
		}
	
	}
	
	
	
	public static void Choice2_1() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("The mysterious object is a key");
		System.out.println("You keep it");
		System.out.println("You keep exploring and find a door");
		System.out.println("Do you try to open it with the key?");
		System.out.println("[1: Yes, 2: No]");
		int choice3 = scanner.nextInt();
		
		switch (choice3) {
		
		case 1:
			
			Choice3_1();
			
			break;
			
		case 2:
			
			
			
			break;
			
		}
		
	}
	
	
	
	public static void Choice3_1() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("Opening the door leads you to a seemingly normal room");
		System.out.println("Should you enter the house?");
		System.out.println("[1: Yes, 2: No]");
		int choice4 = scanner.nextInt();
		
		switch (choice4) {
		
		case 1:
			
			Choice4_1();
			
			break;
			
		case 2:
			
			Choice4_2();
			
			break;
		
		}
	
	}
	
	
	
	public static void Choice4_1() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("The house is weird");
		System.out.println("It looks like it's an incomplete part of a videogame");
		System.out.println("There's also something hidden in the darkness");
		System.out.println("\"You weren't meant to see that\", it says, angrily");
		System.out.println("It kills you \n");
		System.out.println("Ending gotten: Bad ending 1: You know too much \n");
		
	}
	
	
	
	public static void Choice4_2() {
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("You decide not to enter the room");
		System.out.println("You keep exploring and find a weird-looking creature");
		System.out.println("It hasn't seen you... yet");
		System.out.println("What should you do?");
		System.out.println("[1: Intimidate the creature, 2: Leave without it seeing you]");
		int choice5 = scanner.nextInt();
		
		switch (choice5) {
		
		case 1:
			
			
			
			break;
			
		case 2:
			
			
			
			break;
		
		}
		
	}
}
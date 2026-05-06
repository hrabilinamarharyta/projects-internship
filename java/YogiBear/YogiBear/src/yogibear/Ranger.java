/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

import java.awt.Image;
import java.util.Random;

/**
 *
 * @author krist
 */
public class Ranger extends Sprite {
    private double velx = 0;
    private double vely = 0;
    private int prX;
    private int prY;
    
    /**
     * Constructs a Ranger object with the given position, dimensions, and image
     * @param x the x-coordinate
     * @param y the y-coordinate
     * @param width the width of the ranger
     * @param height the height of the ranger
     * @param image the image of the ranger
     */
    public Ranger(int x, int y, int width, int height, Image image) {
        super(x, y, width, height, image);
    }

    /**
     * Randomly selects move direction
     */
    public void setMoveDirection(){
        Random r = new Random();
        boolean horizontally = r.nextBoolean();
        if (horizontally){
            velx = 2;
        }else{
           vely = 2; 
        }
        
    }
    /**
     * Moves the ranger based on its current velocity.
     */
    public void move(){
        x += velx;
        y += vely;
    }
    /**
     * Reverses the ranger's movement direction.
     */
    public void turn(){
        velx = -velx;
        vely = -vely;
    }
    /**
     * Sets previous x and y. Used for collision
     */
    public void setPrevXY(){
        prX=x;
        prY=y;
    }
    public int getPrX() {
        return prX;
    }
    public int getPrY() {
        return prY;
    }
}

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

import java.awt.Image;

/**
 *
 * @author krist
 */
public class Bear extends Sprite {
    private double velx;
    private double vely;
    private int prX;
    private int prY;
    private int numOfLives = 3;
    private int numOfBaskets =0;
    
    /**
     * Constructs a Sprite object with the given position, dimensions, and image
     * @param x the x-coordinate
     * @param y the y-coordinate
     * @param width the width of the sprite
     * @param height the height of the sprite
     * @param image the image of the sprite
     */
    public Bear(int x, int y, int width, int height, Image image) {
        super(x, y, width, height, image);
//        numOfLives = 3;
    }
    /**
     * Changes x by velocity x
     */
    public void moveX() {
        x += velx;
//        System.out.println(x);
    }
    /**
     * Changes y by velocity y
     */
    public void moveY() {
        y += vely;
//        System.out.println(y);

    }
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
    
    public double getVelx() {
        return velx;
    }
    public double getVely() {
        return vely;
    }
    
    public int getNumOfLives() {
        return numOfLives;
    }
    public void setNumOfLives(int n){
        numOfLives = n;
    }
    /**
     * Decrease number of lives by 1 
     */
    public void reduceNumOfLives() {
        numOfLives--;
    }
    public int getNumOfBaskets() {
        return numOfBaskets;
    }
    public void setNumOfBaskets(int n){
        numOfBaskets = n;
    }
    /**
     * Increase number of lives by 1 
     */
    public void increaseNumOfBaskets() {
        numOfBaskets++;
    }

    public void setVelx(double velx) {
        this.velx = velx;
    }
    public void setVely(double vely) {
        this.vely = vely;
    }

}

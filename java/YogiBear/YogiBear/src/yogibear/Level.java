/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

import java.awt.Graphics;
import java.awt.Image;
import java.io.BufferedReader;
import java.io.FileNotFoundException;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import javax.swing.ImageIcon;
/**
 *
 * @author krist
 */
public class Level {
    private ArrayList<Ranger> rangers;
    private ArrayList<Sprite> obstacles;
    private ArrayList<Basket> baskets;
    private int basketNum;
    private final int MOUNTAIN_WIDTH = 32;
    private final int MOUNTAIN_HEIGHT = 32;
    private final int TREE_WIDTH = 40;
    private final int TREE_HEIGHT = 70;
    private final int BASKET_WIDTH = 35;
    private final int BASKET_HEIGHT = 40;
    private final int RANGER_WIDTH = 30;
    private final int RANGER_HEIGHT = 30;
    private int startX;
    private int startY;
//    private ArrayList<Mountain> mountains;
    
    /**
     * Constructor that loads the level from a specified file
     * @param levelPath the path to the level file
     * @throws IOException if there is an error reading the level file
     */
    public Level(String levelPath) throws IOException {
        loadLevel(levelPath);
    }
    
    public void loadLevel(String levelPath) throws FileNotFoundException, IOException {
        BufferedReader br = new BufferedReader(new FileReader(levelPath));
        rangers = new ArrayList<>();
        obstacles = new ArrayList<>();
        baskets = new ArrayList<>();
        int y = 0;
        String line;
        while ((line = br.readLine()) != null) {
            int x = 0;
            for (char blockType : line.toCharArray()) {
                if (blockType=='M') {
                    Image image = new ImageIcon("data/images/mountain.png").getImage();
                    obstacles.add(new Mountain(x * MOUNTAIN_WIDTH, y * MOUNTAIN_HEIGHT, MOUNTAIN_WIDTH, MOUNTAIN_HEIGHT, image));
                }else if (blockType=='T'){
                    Image image = new ImageIcon("data/images/tree.png").getImage();
                    obstacles.add(new Tree(x * TREE_WIDTH, y*MOUNTAIN_HEIGHT+(MOUNTAIN_HEIGHT-TREE_HEIGHT), TREE_WIDTH, TREE_HEIGHT, image));
                }else if (blockType=='B'){
                    Image image = new ImageIcon("data/images/basket.png").getImage();
                    baskets.add(new Basket(x * BASKET_WIDTH, y*MOUNTAIN_HEIGHT+(MOUNTAIN_HEIGHT-BASKET_HEIGHT), BASKET_WIDTH, BASKET_HEIGHT, image));
                }else if (blockType=='R'){
                    Image image = new ImageIcon("data/images/ranger.png").getImage();
                    Ranger rang = new Ranger(x * RANGER_WIDTH, y*MOUNTAIN_HEIGHT+(MOUNTAIN_HEIGHT-RANGER_HEIGHT), RANGER_WIDTH, RANGER_HEIGHT, image);
                    rang.setMoveDirection();
                    rangers.add(rang);
                }else if (blockType=='S'){
                    startX = x* MOUNTAIN_WIDTH;
                    startY = y*MOUNTAIN_HEIGHT;
                }
                x++;
            }
            y++;
        }
        basketNum = baskets.size();
    }
    /**
     * Checks for collisions between the bear and obstacles in the level
     * @param bear the bear to check collisions with
     */
    public void collides(Bear bear){
        
        for (Sprite obstacle : obstacles) {
            if (bear.collides(obstacle)) {

                if ((bear.getPrX()+bear.getWidth()<=obstacle.getX() && bear.getX()+bear.getWidth()>obstacle.getX())||(bear.getPrX()>=obstacle.getX()+obstacle.getWidth() && bear.getX()<obstacle.getX() + obstacle.getWidth())){
                    bear.setX(bear.getPrX());
                    bear.setVelx(0);
                }
                if ((bear.getPrY()+bear.getHeight()<=obstacle.getY() && bear.getY()+bear.getHeight()>obstacle.getY())||(bear.getPrY()>=obstacle.getY()+obstacle.getHeight() && bear.getY()<obstacle.getY() + obstacle.getHeight())){
                    bear.setY(bear.getPrY());
                    bear.setVely(0);
                }
            }
        }
    }
    /**
     * Checks if the bear collides with any baskets and collects them.
     * @param bear the bear character to check for collisions.
     * @return true if the bear collects a basket, false otherwise.
     */
    public boolean collidesBaskets(Bear bear){
        Basket collidedWith = null;
        for (Basket basket : baskets) {
            if (bear.collides(basket)) {
                collidedWith = basket;
                break;
         
            }
        }
        if (collidedWith != null) {
            bear.increaseNumOfBaskets();
            baskets.remove(collidedWith);
            return true;
            
        } 
        return false;
    }
    /**
     * Moves rangers
     */
    public void updateRangers(){
        for (Ranger ranger : rangers) {
            ranger.setPrevXY();
            ranger.move();
            for (Sprite obstacle : obstacles) {
                
                if (ranger.collides(obstacle)) {
                    ranger.setX(ranger.getPrX());
                    ranger.setY(ranger.getPrY());
                    ranger.turn();
            }
        }
           
        }
    }
    /**
     * Checks if the bear collides with any ranger in the level.
     * @param bear the bear to check for collisions.
     * @return true if the bear collides with a ranger, false otherwise.
     */
    public boolean collisionWithRanger(Bear bear){
        int u = Math.max(bear.getHeight(), bear.getWidth());
        for (Ranger ranger : rangers) {
            double dx = bear.getX() - ranger.getX();
            double dy = bear.getY() - ranger.getY();
            double dist = Math.sqrt(dx*dx+dy*dy);
            if (dist<=u){
                return true;
            }
           
        }
        return false;
    }
    /**
     * Draws level
     * @param g
     */
    public void draw(Graphics g) {
        for (Sprite brick : obstacles) {
            brick.draw(g);
        }
        for (Basket basket : baskets) {
            basket.draw(g);
        }
        for (Ranger ranger : rangers) {
            ranger.draw(g);
           
        }
    }
    public int getBasketsNum(){
        return basketNum;
    }
    public int getStartX(){
        return startX;
    }
    public int getStartY(){
        return startY;
    }
}

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package yogibear;

import java.sql.SQLException;
import java.util.Random;
import java.util.logging.Logger;

/**
 *
 * @author krist
 */
public class YogiBear {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
//        YogiBearGUI gui = new YogiBearGUI();
        try {
            YogiBearGUI gui = new YogiBearGUI();
        } catch (SQLException ex) {
            Logger.getLogger(YogiBear.class.getName()).log(java.util.logging.Level.SEVERE, null, ex);
        }
    }
    
}
